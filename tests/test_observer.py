import asyncio
import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'homelabs/operations'))
from delivery import evidence
from observer import fetch, observe

FIXTURES = ROOT / 'homelabs/operations/fixtures/v1'
START = '2026-01-01T09:00:00Z'
GOOD = (FIXTURES / 'good.raw').read_bytes()
REPLY = ('http-200', GOOD, ('inventory', START))


def attempts(count):
    return [('inventory', START, str(n)) for n in range(count)]


class Delivery(unittest.TestCase):
    def test_shared_fixture_and_c(self):
        rows = json.loads((FIXTURES / 'deliveries.json').read_text())
        for row in rows:
            with self.subTest(row=row['attempt_id']):
                path, published = row.pop('raw'), row.pop('published')
                raw = (FIXTURES / path).read_bytes() if path else None
                self.assertEqual(evidence(*(row[k] for k in
                    ('source','scheduled_utc','attempt_id','observed_utc')), raw, published), row)
                if path:
                    checker = ROOT / 'homelabs/foundations/bin/check'
                    self.assertEqual(subprocess.run([checker], input=raw, capture_output=True,
                                                    timeout=2).returncode, int(row['body_verdict'] != 'valid'))

    def test_contract_boundaries_are_independent(self):
        rows = json.loads((FIXTURES / 'deliveries.json').read_text())
        self.assertEqual([r['delivery_verdict'] for r in rows[:7]],
                         ['early','good','good','late','wrong-interval','wrong-source','unknown'])
        self.assertTrue(all(r['delivery_verdict'] == 'invalid' for r in rows[7:]))


class Observer(unittest.IsolatedAsyncioTestCase):
    async def test_admission_and_worker_failure(self):
        release = asyncio.Event()
        active = peak = 0
        rows = []

        async def req(item):
            nonlocal active, peak
            active += 1
            peak = max(peak, active)
            try:
                await release.wait()
                if item[2] == '2':
                    raise RuntimeError('injected')
                return REPLY
            finally:
                active -= 1

        def emit(row):
            rows.append(row)
            if row['outcome'] == 'refused':
                self.assertEqual(row['attempt_id'], '12')
                # Call tasks start on the next scheduler turn; wait for the four holders below.

        task = asyncio.create_task(observe(attempts(13), req, emit))
        async def held():
            while active < 4 or not rows:
                await asyncio.sleep(0)
        await asyncio.wait_for(held(), 1)
        self.assertEqual([(r['attempt_id'], r['outcome']) for r in rows], [('12','refused')])
        release.set()
        await task
        self.assertEqual((peak, active), (4, 0))
        self.assertEqual({r['attempt_id'] for r in rows}, set(map(str,range(13))))
        self.assertCountEqual([r['outcome'] for r in rows], ['refused','worker-error']+['observed']*11)

    async def test_cancel_active_and_waiting(self):
        started = asyncio.Event()
        rows = []
        async def req(_):
            started.set()
            await asyncio.Future()
        task = asyncio.create_task(observe(attempts(12), req, rows.append))
        await asyncio.wait_for(started.wait(), 1)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertEqual(len(rows), 12)
        self.assertEqual({r['outcome'] for r in rows}, {'cancelled'})
        self.assertEqual(len(asyncio.all_tasks()), 1)

    async def test_late_result_is_not_counted(self):
        async def req(_):
            try:
                await asyncio.Future()
            except asyncio.CancelledError:
                return REPLY
        rows = []
        await observe(attempts(12), req, rows.append, total=.05, call=.05)
        self.assertEqual(len(rows), 12)
        self.assertEqual({r['outcome'] for r in rows}, {'timeout','expired'})
        self.assertTrue(all(r['observed_utc'] is None for r in rows))

    async def test_wire_parity_and_trickle_timeout(self):
        closed = asyncio.Event()
        async def serve(reader, writer):
            try:
                request = await reader.readuntil(b'\r\n\r\n')
                path = request.split()[1][1:].decode()
                if path == 'slow':
                    writer.write(b'HTTP/1.0 200 OK\r\n\r\n1')
                    await writer.drain()
                    await reader.read()
                elif path in ('redirect','unhealthy'):
                    writer.write(b'HTTP/1.0 302 Redirect\r\nLocation: /good\r\n\r\n' if path == 'redirect'
                                 else b'HTTP/1.0 503 Unavailable\r\n\r\n')
                else:
                    raw = b'1'*80 if path == 'oversize' else (FIXTURES/(path+'.raw')).read_bytes()
                    writer.write(b'HTTP/1.0 200 OK\r\n\r\n' + raw)
            finally:
                writer.close()
                await writer.wait_closed()
                if 'path' in locals() and path == 'slow':
                    closed.set()
        async with await asyncio.start_server(serve, '127.0.0.1', 0) as server:
            port = server.sockets[0].getsockname()[1]
            for path in ['reordered','good','duplicate','missing-id','nul','oversize','redirect','unhealthy','slow']:
                rows = []
                await observe(attempts(1), lambda _: fetch(port, '/'+path), rows.append, call=.2)
                outcome = rows[0]
                if path == 'slow':
                    self.assertEqual(outcome['outcome'], 'timeout')
                    await asyncio.wait_for(closed.wait(), 1)
                elif path in ('redirect','unhealthy'):
                    self.assertEqual(outcome['health'], 'http-302' if path == 'redirect' else 'http-503')
                    self.assertEqual(outcome['body_verdict'], 'unknown')
                else:
                    self.assertEqual(outcome['body_verdict'], 'valid' if path in ('reordered','good') else 'invalid')


class Incident(unittest.TestCase):
    def test_two_actions_and_no_retroactive_success(self):
        sys.path.insert(0, str(ROOT / 'homelabs/incident'))
        from controller import reconcile
        for action in ['baseline','reader','rollback','both']:
            verdicts = [r['delivery_verdict'] for r in reconcile(action)]
            self.assertEqual(verdicts[:2], ['wrong-interval','unknown'])
            future = {'both':'good', 'reader':'wrong-interval'}.get(action, 'unknown')
            self.assertEqual(verdicts[-2:], [future, future])
            if action in ('rollback', 'both'):
                self.assertEqual(verdicts[2], 'late')
