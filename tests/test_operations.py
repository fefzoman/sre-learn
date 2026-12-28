import sys,unittest,threading,urllib.request
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'homelabs'/'operations'))
import lab
class Test(unittest.TestCase):
    def test_denominator(self):
        self.assertEqual(list(lab.verdicts(*lab.baseline()).values()),['good','good','invalid','good','missing','good'])
    def test_boundary(self):
        self.assertEqual(lab.verdicts({1:600},{1:[(600,lab.GOOD)]})[1],'late')
        self.assertEqual(lab.verdicts({1:600},{1:[(2,lab.GOOD)]*2})[1],'multiple')
    def test_placement(self):
        self.assertFalse(lab.placement([900,900])['rollout_room'])
        self.assertTrue(lab.placement([1200,900])['rollout_room'])
    def test_budget(self):
        self.assertTrue(lab.budget(21)['within_slo']);self.assertFalse(lab.budget(22)['within_slo'])
    def test_drain(self):
        self.assertEqual(lab.drain(1200,40,50),120);self.assertIsNone(lab.drain(1200,40,40))
    def test_gate(self):
        for c,key in [('bad','previous'),('good','candidate')]:
            r=lab.release(c);self.assertEqual(r['deployed'],r[key])
    def test_replay(self):
        r=lab.replay();self.assertTrue(r['match']);self.assertEqual(r['total'],550)
        self.assertEqual(r['missing_before_replay'],[9,10]);self.assertEqual(r['retries'],['replay']*3);self.assertEqual(r['conflict'],'conflict')
    def test_route(self):self.assertEqual(lab.dependencies({'x':[1,0,1,1]})['x'],'route')
    def test_drill(self):self.assertNotIn('assessment',lab.incident(False))
    def test_http(self):
        with lab.http.server.ThreadingHTTPServer(('127.0.0.1',0),lab.Handler) as srv:
            t=threading.Thread(target=srv.serve_forever,daemon=True);t.start()
            try:
                for endpoint,expected in [('metrics',b'batch_windows 6'),('duplicate',b'102\n102'),('good',b'102\n103')]:
                    with urllib.request.urlopen('http://127.0.0.1:%d/%s'%(srv.server_port,endpoint),timeout=3) as r:
                        self.assertIn(expected,r.read())
            finally:srv.shutdown();t.join(2)
