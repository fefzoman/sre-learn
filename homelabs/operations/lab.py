"""Reproducible offline experiments. Python 3.10+, standard library only."""
from collections import Counter
from datetime import timedelta
import argparse
import hashlib
import http.server
import json
import math
import sqlite3
import subprocess
import sys
import tempfile
from pathlib import Path

from delivery import correct, utc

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
        elif rows[0][0]<due-600: result[k]='early'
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

def drain_trial(service):
    """Simulated queue: reserve current demand first; observe up to 300 ticks."""
    backlog, demand = 1200, 40
    missed = replayed = 0
    drained = None
    for second in range(1, 301):
        available = min(service, demand) if second <= 10 else service
        missed += max(0, demand-available)
        work = min(backlog, max(0, available-demand))
        replayed += work
        backlog -= work
        if backlog == 0:
            drained = second
            break
    return dict(simulated_seconds=drained, current_refused=missed,
                replayed=replayed, backlog=backlog)


def dependencies(cases):
    # Explicit truth table, not an IAM evaluator.
    return {k:next((step for step,ok in [('DNS',dns),('route',route),('S3 authorization',s3),
             ('KMS authorization',kms)] if not ok),'success') for k,(dns,route,s3,kms) in cases.items()}

def permission(contract, principal, action, object_key, decrypt_key):
    """Synthetic allow-list, not IAM or KMS policy evaluation."""
    return (principal == contract['principal'] and action == contract['read_action']
            and object_key.startswith(contract['key_prefix']) and decrypt_key == contract['decrypt_key'])


def scope(plan):
    contract = plan['planned_values']['outputs']['contract']['value']
    good = ['inventory-reader', 's3:GetObject', 'reports/v2/inventory/09-00.txt', 'inventory-key']
    cases = {'candidate': good, 'previous-prefix': [*good[:2], 'reports/v1/inventory/09-00.txt', good[3]],
             'wrong-key': [*good[:3], 'other-key'], 'write': [good[0], 's3:PutObject', *good[2:]]}
    return {name: permission(contract, *request) for name, request in cases.items()}


def release(candidate):
    # Release gate: same HTTP result, different delivered data.
    old=b'101\n102\n103\n'
    new={'bad':b'101\n102\n102\n','good':b'103\n102\n101\n','unknown':None}[candidate]
    digest=lambda x:hashlib.sha256(x).hexdigest()
    ok=new is not None and correct(new)
    previous=digest(old)
    staged=digest(new) if new is not None else None
    return dict(status=200,candidate=staged,previous=previous,
                action='promote' if ok else 'hold' if new is None else 'abort',
                deployed=staged if ok else previous,
                previous_body_valid=correct(old))

def claim(db,key,amount):
    # One unique output and an explicit conflict. Queue acknowledgement is external.
    with db:
        row=db.execute('select amount from result where id=?',(key,)).fetchone()
        if row:return 'replay' if row==(amount,) else 'conflict'
        db.execute('insert into result values (?,?)',(key,amount))
        db.execute('insert into complete values (?)',(key,))
        return 'new'

def replay():
    fixture=json.loads((Path(__file__).parent/'fixtures/v1/transactions.json').read_text())
    entries=fixture['entries']
    with tempfile.TemporaryDirectory() as folder:
        src=sqlite3.connect(str(Path(folder)/'worker.db'))
        backup=sqlite3.connect(str(Path(folder)/'snapshot.db'))
        clean=sqlite3.connect(':memory:')
        try:
            src.executescript('create table result(id integer primary key,amount integer);create table complete(id integer primary key);')
            for row in entries[:8]:claim(src,*row)
            src.backup(backup)
            claim(src,*entries[8])
            child = subprocess.run(
                [sys.executable, '-c',
                 'import os,sqlite3,sys; from lab import claim; '
                 'claim(sqlite3.connect(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])); os._exit(17)',
                 str(Path(folder)/'worker.db'), *map(str,entries[9])],
                cwd=Path(__file__).resolve().parent, timeout=5)
            if child.returncode != 17:
                raise RuntimeError(f'Expected crash after commit; got {child.returncode}')
            # The process exited before acknowledging. Replay via the original key.
            receipts=[claim(src,*row) for row in fixture['retries']]
            conflict=claim(src,*fixture['conflict'])
            backup.backup(clean)
            lost=[k for k in range(1,11) if not clean.execute('select 1 from result where id=?',(k,)).fetchone()]
            for k,v in entries:
                if k in lost:claim(clean,k,v)
            def ledger(db):return db.execute('select id,amount from result inner join complete using(id) order by id').fetchall()
            return dict(crash_exit=child.returncode,retries=receipts,conflict=conflict,missing_before_replay=lost,restored=len(ledger(clean)),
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
                '/ready':'ready\n','/stale':'101\n102\n103\n'}
        body=routes.get(self.path,'unknown\n').encode()
        self.send_response(200 if self.path in routes else 404)
        self.send_header('Content-Type','text/plain; charset=utf-8')
        self.send_header('Content-Length',str(len(body)))
        if self.path in ('/good','/duplicate','/stale'):
            scheduled=utc('2026-01-01T09:00:00Z')
            if self.path=='/stale': scheduled-=timedelta(minutes=10)
            self.send_header('X-Source','inventory')
            self.send_header('X-Scheduled-UTC',scheduled.isoformat())
        self.end_headers();self.wfile.write(body)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('case',choices='placement ledger cloud scope release serve replay capacity incident'.split())
    p.add_argument('--bad',type=int,default=21)
    p.add_argument('--service',type=int,default=50)
    p.add_argument('--candidate',choices=['bad','good','unknown'],default='bad')
    p.add_argument('--plan-json', type=Path)
    p.add_argument('--reveal',action='store_true')
    a=p.parse_args()
    if a.case=='placement':out=[placement(x) for x in [[900,900],[1200,900],[0,1200]]]
    if a.case=='ledger':out=verdicts(*baseline())
    if a.case=='cloud':out=dependencies({'nominal':[1,1,1,1],'timeout':[1,0,1,1],'denied':[1,1,1,0]})
    if a.case=='scope':
        if a.plan_json is None:
            p.error('scope requires --plan-json from terraform show -json')
        out=scope(json.loads(a.plan_json.read_text()))
    if a.case=='release':out=release(a.candidate)
    if a.case=='serve':
        with http.server.ThreadingHTTPServer(('127.0.0.1',8765),Handler) as httpd:
            print('Lab only at http://127.0.0.1:8765',flush=True)
            try:httpd.serve_forever()
            except KeyboardInterrupt:pass
        return
    if a.case=='replay':out=replay()
    if a.case=='capacity':out={'drain_seconds':drain(1200,40,a.service),'trial':drain_trial(a.service),'budget':budget(a.bad)}
    if a.case=='incident':out=incident(a.reveal)
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
