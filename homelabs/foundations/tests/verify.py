"""Run with make test, or point at a learner's checker with python3 tests/verify.py ./my-check."""
import pathlib as pl, sys, subprocess as sp, tempfile, socket, time, signal, selectors
root=pl.Path(__file__).resolve().parents[1]
b=root/'bin'
checker=pl.Path(sys.argv[1]).resolve() if len(sys.argv)>1 else b/'check'
def expect(command, status, data=b''):
    res=sp.run(command,input=data,capture_output=True,timeout=6)
    if res.returncode!=status: raise SystemExit(f'{command} input={data[:50]!r} expected {status}, got {res.returncode}: {res.stderr[:200]!r}')
    return res
cases=[(b'101\n102\n103\n',0),(b'103\n102\n101',0),(b'101\n102\n102\n',1),(b'',1),
       (b'101\n102\n',1),(b'101\n102\n104\n',1),(b'101\n102\n103\n\n',1),
       (b'101\n102\n103\0',1),(b'101\n102\n'+b'0'*8000+b'103',1),
       (b'+101\n102\n103',1),(b'101\n102\n103\r\n',1)]
for data,rc in cases:
    res=expect([checker],rc,data)
    if data==cases[2][0]:
        if not all(t in res.stderr for t in (b'duplicate 102',b'missing 103')):raise SystemExit('Name both the duplicate and missing ID on stderr')
with tempfile.TemporaryDirectory() as tmp:
    path=pl.Path(tmp)
    expect([checker,path/'absent'],2)
    expect([checker,root/'data/good.txt'],0)
    print('Checker passed 13 cases')
    if len(sys.argv)>1:sys.exit(0)
    for name,rc in [('good',0),('short',1),('duplicate',0)]:
        expect([b/'count'],rc,(root/'data'/(name+'.txt')).read_bytes())
    with socket.socket() as s:
        s.bind(('127.0.0.1',0))
        port=str(s.getsockname()[1])
        s.listen()
        expect([b/'tcp','127.0.0.1',port],0)
    # Close the listener to test refusal, not the behavior of a bound inactive socket.
    expect([b/'tcp','127.0.0.1',port],3)
    with sp.Popen([b/'worker'],cwd=path,stderr=sp.PIPE) as w:
        try:
            with selectors.DefaultSelector() as sel:
                sel.register(w.stderr,selectors.EVENT_READ)
                if not sel.select(4) or w.stderr.readline()!=b'start 1\n': raise RuntimeError('worker start')
            w.send_signal(signal.SIGTERM)
            _,log=w.communicate(timeout=9)
            if w.returncode or log!=b'published 1\nstopped\n' or (path/'result.txt').read_text()!='complete 1\n' or (path/'result.tmp').exists():raise RuntimeError(log)
        finally:
            if w.poll() is None: w.kill()
    print('Count, loopback TCP success/refusal and mid-batch SIGTERM passed')
