"""Reproducible offline experiments. Python 3.10+, standard library only."""
from collections import Counter
import argparse
import hashlib
import http.server
import json
import math
import sqlite3
import tempfile
from pathlib import Path

GOOD = (101,102,103)
DUP = (101,102,102)
def verdicts(expected, outputs):
    """Expected maps interval IDs to exclusive deadlines. Never infer it from output."""
    result={}
    for k,due in expected.items():
        rows=outputs.get(k,[])
        if not rows: result[k]='missing'
        elif len(rows)!=1: result[k]='multiple'
        elif sorted(rows[0][1])!=list(GOOD): result[k]='invalid'
        elif rows[0][0]>=due: result[k]='late'
        else: result[k]='good'
    return result

def baseline():
    expected={k:(k+1)*600 for k in range(6)}
    rows={k:[(k*600+100,GOOD)] for k in expected}
    rows[2]=[(1300,DUP)]
    del rows[4]
    return expected,rows

def placement(nodes):
    # A deliberately small model. One 600m Pod per replica, 2 replicas, 1 surge.
    eligible=[max(0,n)//600 for n in nodes]
    return dict(free_millicores=nodes,replica_slots=eligible,
                steady=sum(eligible)>=2,rollout_room=sum(eligible)>=3)

def metrics():
    exp,out=baseline()
    counts=Counter(verdicts(exp,out).values())
    lines=['# TYPE batch_windows gauge','batch_windows 6','# TYPE batch_verdicts gauge']
    for name in ('good','missing','late','multiple','invalid'):
        lines.append('batch_verdicts{verdict="%s"} %d'%(name,counts[name]))
    return '\n'.join(lines)+'\n'

def budget(bad):
    if not 0<=bad<=4320:raise ValueError('0..4320 bad windows')
    return dict(bad=bad,good=4320-bad,allowed=21,remaining=21-bad,
                sli_pct=round((4320-bad)*100/4320,5),within_slo=bad*200<=4320)

def drain(q,arrival,service):
    if min(q,arrival,service)<0:raise ValueError('negative input')
    if q==0:return 0
    if service<=arrival:return None
    return math.ceil(q/(service-arrival))

def dependencies(cases):
    # Explicit truth table, not an IAM evaluator.
    return {k:next((step for step,ok in [('DNS',dns),('route',route),('S3 authorization',s3),
             ('KMS authorization',kms)] if not ok),'success') for k,(dns,route,s3,kms) in cases.items()}

def release(candidate):
    # Release gate: same HTTP result, different delivered data.
    old=b'101\n102\n103\n'
    new={'bad':b'101\n102\n102\n','good':b'103\n102\n101\n'}[candidate]
    digest=lambda x:hashlib.sha256(x).hexdigest()
    ok=sorted(new.splitlines())==sorted(old.splitlines())
    return dict(status=200,candidate=digest(new),previous=digest(old),action='promote' if ok else 'hold',
                deployed=digest(new if ok else old))

def claim(db,key,amount):
    # One unique output and an explicit conflict. Queue acknowledgement is external.
    with db:
        row=db.execute('select amount from result where id=?',(key,)).fetchone()
        if row:return 'replay' if row==(amount,) else 'conflict'
        db.execute('insert into result values (?,?)',(key,amount))
        db.execute('insert into complete values (?)',(key,))
        return 'new'

def replay():
    with tempfile.TemporaryDirectory() as folder:
        src=sqlite3.connect(str(Path(folder)/'worker.db'))
        backup=sqlite3.connect(str(Path(folder)/'snapshot.db'))
        clean=sqlite3.connect(':memory:')
        try:
            src.executescript('create table result(id integer primary key,amount integer);create table complete(id integer primary key);')
            for k in range(1,9):claim(src,k,k*10)
            src.backup(backup)
            for k in (9,10):claim(src,k,k*10)
            # Model a lost acknowledgement after the transaction commits.
            receipts=[claim(src,k,k*10) for k in (1,9,10)]
            conflict=claim(src,10,999)
            backup.backup(clean)
            lost=[k for k in range(1,11) if not clean.execute('select 1 from result where id=?',(k,)).fetchone()]
            for k in lost:claim(clean,k,k*10)
            def ledger(db):return db.execute('select id,amount from result inner join complete using(id) order by id').fetchall()
            return dict(retries=receipts,conflict=conflict,missing_before_replay=lost,restored=len(ledger(clean)),
                        total=sum(v for _,v in ledger(clean)),match=ledger(clean)==ledger(src))
        finally:
            src.close();backup.close();clean.close()

def incident(reveal):
    events=[('09:00','release B enabled'),('09:02','write for interval 09:00 returned HTTP 200'),
            ('09:10','downstream rejected the 09:00 data'),('09:11','two workers Ready, 0 restarts'),
            ('09:20','09:10 output still absent'),('09:21','input files exist for both intervals'),
            ('09:22','09:00 rows 101,102,102'),('09:23','09:10 attempt waiting for a database connection')]
    result={'utc_events':events}
    if reveal:
        result['assessment']={'misses':2,'actions':['Pause publication of invalid data. Compare with A before attributing cause.',
            'Inspect pool saturation and competing clients before adding replicas.',
            'Restore correct content and bounded connection demand. Replay by original ID.',
            'Verify both repaired outputs and two new on-time windows. Keep both historical misses.']}
    return result

class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        routes={'/metrics':metrics(),'/good':'101\n102\n103\n','/duplicate':'101\n102\n102\n',
                '/ready':'ready\n'}
        body=routes.get(self.path,'unknown\n').encode()
        self.send_response(200 if self.path in routes else 404)
        self.send_header('Content-Type','text/plain; charset=utf-8')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers();self.wfile.write(body)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('case',choices='placement ledger cloud release serve replay capacity incident'.split())
    p.add_argument('--bad',type=int,default=21)
    p.add_argument('--service',type=int,default=50)
    p.add_argument('--candidate',choices=['bad','good'],default='bad')
    p.add_argument('--reveal',action='store_true')
    a=p.parse_args()
    if a.case=='placement':out=[placement(x) for x in [[900,900],[1200,900],[0,1200]]]
    if a.case=='ledger':out=verdicts(*baseline())
    if a.case=='cloud':out=dependencies({'nominal':[1,1,1,1],'timeout':[1,0,1,1],'denied':[1,1,1,0]})
    if a.case=='release':out=release(a.candidate)
    if a.case=='serve':
        with http.server.ThreadingHTTPServer(('127.0.0.1',8765),Handler) as httpd:
            print('Lab only at http://127.0.0.1:8765',flush=True)
            try:httpd.serve_forever()
            except KeyboardInterrupt:pass
        return
    if a.case=='replay':out=replay()
    if a.case=='capacity':out={'drain_seconds':drain(1200,40,a.service),'budget':budget(a.bad)}
    if a.case=='incident':out=incident(a.reveal)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
