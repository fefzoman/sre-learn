"""Repeatable tabletop controller. No resources or records are changed."""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'operations'))
from delivery import evidence


def reconcile(action):
    def row(window, attempt, observed, published):
        stamp = lambda t: f'2026-01-01T{t}:00Z' if t else None
        body = b'101\n102\n103\n' if observed else None
        return evidence('inventory', stamp(window), attempt, stamp(observed), body,
                        ('inventory', stamp(published)) if published else None)
    rows = [row('09:00','check-1','09:02','08:50'),
            row('09:10','check-2',None,None)]
    if action in ('rollback', 'both'):
        rows.append(row('09:00','check-3','09:22','09:00'))
    for i, window in enumerate(('09:30','09:40')):
        reader = action in ('reader', 'both')
        published = window if action == 'both' else '08:50'
        rows.append(row(window, f'new-{i}', window if reader else None,
                        published if reader else None))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', choices=['baseline','reader','rollback','both'])
    print(json.dumps(reconcile(parser.parse_args().action), indent=2))


if __name__ == '__main__':
    main()
