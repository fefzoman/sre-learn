"""Bounded independent HTTP observer for the disposable IPv4 loopback lab."""
import argparse
import asyncio
from datetime import datetime, timezone
import json
import time

from delivery import evidence, utc


async def fetch(port, path):
    # shortcut: loopback HTTP/1.0 with connection close, use a full client for general HTTP.
    reader, writer = await asyncio.open_connection('127.0.0.1', port, limit=4096)
    try:
        writer.write(f'GET {path} HTTP/1.0\r\nHost: localhost\r\nConnection: close\r\n\r\n'.encode('ascii'))
        await writer.drain()
        head = (await reader.readuntil(b'\r\n\r\n')).split(b'\r\n')
        protocol, code, *_ = head[0].split()
        if protocol not in (b'HTTP/1.0', b'HTTP/1.1'):
            raise ValueError('not HTTP')
        status = int(code)
        if status != 200:
            return f'http-{status}', None, None
        headers = dict((k.lower(), v.strip()) for k, v in (line.split(b':', 1) for line in head[1:-2]))
        if b'transfer-encoding' in headers:
            raise ValueError('unsupported framing')
        try:
            await reader.readexactly(65)
            return 'http-200-oversize', b'', None
        except asyncio.IncompleteReadError as err:
            raw = err.partial
        if b'content-length' in headers and int(headers[b'content-length']) != len(raw):
            raise ValueError('incomplete body')
        published = None
        if b'x-source' in headers and b'x-scheduled-utc' in headers:
            published = (headers[b'x-source'].decode('ascii'), headers[b'x-scheduled-utc'].decode('ascii'))
            utc(published[1])
        return 'http-200', raw, published
    finally:
        writer.close()


async def observe(attempts, request, emit, *, total=2.0, call=1.0):
    """Request must be cancellation-cooperative. Emit one terminal record per offered ID."""
    attempts = list(attempts)
    if (not 0 < call <= total or len({a[2] for a in attempts}) != len(attempts)
            or any(not source or not attempt or not utc(scheduled)
                   for source, scheduled, attempt in attempts)):
        raise ValueError('invalid budgets or attempt manifest')
    queue = asyncio.Queue(8)
    stop = time.monotonic() + total

    def finish(item, outcome, started=None, health=None, raw=None, published=None):
        now = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z') if health else None
        record = evidence(*item, now, raw, published)
        emit(dict(record, outcome=outcome, health=health,
                  elapsed_ms=None if started is None else round((time.monotonic()-started)*1000, 2)))

    async def worker():
        while True:
            item = await queue.get()
            started = time.monotonic()
            try:
                remaining = stop - started
                if remaining <= 0:
                    finish(item, 'expired')
                    continue
                deadline = min(stop, started+call)
                try:
                    health, raw, published = await asyncio.wait_for(request(item), min(remaining, call))
                except asyncio.TimeoutError:
                    finish(item, 'timeout', started)
                except (OSError, EOFError, ValueError, asyncio.LimitOverrunError):
                    finish(item, 'transport-error', started)
                except asyncio.CancelledError:
                    finish(item, 'cancelled', started)
                    raise
                except Exception:
                    finish(item, 'worker-error', started)
                else:
                    if time.monotonic() >= deadline:
                        finish(item, 'timeout', started)
                    else:
                        finish(item, 'observed', started, health, raw, published)
            finally:
                queue.task_done()

    workers = [asyncio.create_task(worker()) for _ in range(4)]
    offered = 0
    try:
        for item in attempts:
            offered += 1
            try:
                queue.put_nowait(item)
            except asyncio.QueueFull:
                finish(item, 'refused')
            if offered == 4:
                await asyncio.sleep(0)  # Dispatch the first wave before filling waiting slots.
        await queue.join()
    finally:
        for task in workers:
            task.cancel()
        await asyncio.gather(*workers, return_exceptions=True)
        while not queue.empty():
            finish(queue.get_nowait(), 'cancelled')
            queue.task_done()
        for item in attempts[offered:]:
            finish(item, 'cancelled')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('path', choices=['good', 'duplicate', 'ready', 'missing', 'stale'])
    p.add_argument('--port', type=int, default=8765)
    p.add_argument('--scheduled', default='2026-01-01T09:00:00Z')
    args = p.parse_args()
    asyncio.run(observe([('inventory', args.scheduled, 'try-1')],
                        lambda _: fetch(args.port, '/' + args.path),
                        lambda record: print(json.dumps(record))))


if __name__ == '__main__':
    main()
