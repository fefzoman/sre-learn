"""Check internal routes, optional sibling inventory, and exact pinned destinations."""
import argparse
from functools import lru_cache
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit

BASE = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids, self.links, self.repeats = set(), [], []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            if d['id'] in self.ids:
                self.repeats.append(d['id'])
            self.ids.add(d['id'])
        if tag == 'a' and 'href' in d:
            self.links.append(d)


@lru_cache(None)
def page(path):
    return Page(path.read_text())


def resolve(parent, repo, aliases):
    return next((parent / name for name in [repo, *aliases] if (parent / name).is_dir()), None)


@lru_cache(None)
def pinned(folder, revision, path):
    git = subprocess.run(['git', '-C', str(folder), 'show', f'{revision}:{path}'],
                         capture_output=True, text=True)
    return git.stdout if git.returncode == 0 else None


def check_siblings(parent, sources):
    missing, errors = [], []
    for repo, rev in sources['revisions'].items():
        folder = resolve(parent, repo, sources['aliases'].get(repo, []))
        if folder is None:
            missing.append(repo)
            folder = resolve(parent, sources['audit_only'].get(repo, repo), [])
            if folder is None:
                continue
        for key, lesson in sources['lessons'].items():
            if lesson['name'] != repo:
                continue
            path, anchor = lesson['path'], lesson.get('anchor')
            local = folder / path
            html = pinned(folder, rev, path)
            if html is None:
                errors.append(f'{key}: {folder.name}@{rev}:{path} unavailable')
            elif anchor:
                line = html.splitlines()[lesson['line']-1:lesson['line']]
                if not line or not re.search(r'\bid\s*=\s*["\']'+re.escape(anchor)+r'["\']', line[0]):
                    errors.append(f'{key}: pinned line {lesson["line"]} is not #{anchor}')
            if not local.is_file() or anchor and anchor not in page(local).ids:
                errors.append(f'{key}: missing local {folder.name}/{path}#{anchor or ""}')
    return missing, errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--siblings', type=Path, help='Directory containing sibling checkouts')
    args = parser.parse_args()
    sources = json.loads((BASE / 'course/links.json').read_text())
    errors = []
    refs = set()
    for name in ['index.html', 'foundations.html']:
        path = BASE / name
        parsed = page(path)
        if parsed.repeats:
            errors.append(f'{name}: repeated IDs {parsed.repeats}')
        for attrs in parsed.links:
            for href in [attrs['href'], attrs.get('data-local', '')]:
                u = urlsplit(href)
                if not href or u.scheme or u.path.startswith('../'):
                    continue
                dest = BASE / unquote(u.path) if u.path else path
                if not dest.is_file() or u.fragment and unquote(u.fragment) not in page(dest).ids:
                    errors.append(f'{name}: missing {href}')
            if 'data-local' in attrs:
                refs.add(attrs['href'])
                local = attrs['data-local']
                if local.startswith('../') and local.split('/')[1] not in (
                    set(sources['revisions']) | {x for a in sources['aliases'].values() for x in a}
                ):
                    errors.append(f'{name}: unexpected local target {local}')
    if args.siblings:
        missing, mismatched = check_siblings(args.siblings, sources)
        errors.extend(mismatched)
        if missing:
            errors.append('Missing canonical/local destinations (offline fallback available): '+', '.join(missing))
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'Internal links checked; {len(refs)} distinct pinned references.'
          + (' Sibling paths and pinned fragments checked.' if args.siblings else ''))


if __name__ == '__main__':
    main()
