"""Check internal routes, optional sibling inventory, and exact pinned destinations."""
import argparse
from functools import lru_cache
from html.parser import HTMLParser
import json
from pathlib import Path
import subprocess
from urllib.parse import unquote, urlsplit

BASE = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids, self.links, self.repeats = {}, [], []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        for attr, value in attrs:
            if attr == 'id':
                lines = self.ids.setdefault(value, [])
                if lines:
                    self.repeats.append(value)
                lines.append(self.getpos()[0])
        if tag == 'a' and 'href' in d:
            self.links.append(d)


@lru_cache(None)
def page(path):
    return Page(path.read_bytes().decode('utf-8'))


@lru_cache(None)
def pinned(folder, revision, path):
    git = subprocess.run(['git', '-C', str(folder), 'show', f'{revision}:{path}'],
                         capture_output=True)
    return Page(git.stdout.decode('utf-8')) if git.returncode == 0 else None


GITHUB = 'https://github.com/fefzoman/'


def expected_refs(sources):
    refs = {}
    for key, lesson in sources['lessons'].items():
        repo, path = lesson['name'], lesson['path']
        web = f'{GITHUB}{repo}/blob/{sources["revisions"][repo]}/{path}'
        if 'anchor' in lesson:
            web += f'#L{lesson["line"]}'
            path += '#' + lesson['anchor']
        alias = sources['aliases'].get(repo)
        refs[web] = key, f'../{repo}/{path}', f'../{alias}/{path}' if alias else None
    return refs


def check_siblings(parent, refs):
    errors = []
    for key, attrs in refs.values():
        web = urlsplit(attrs['data-web'])
        rev, path = web.path.split('/blob/', 1)[1].split('/', 1)
        targets = [attrs['data-local'], attrs.get('data-local-alias')]
        for target in filter(None, targets):
            local = urlsplit(target)
            _, folder, file = unquote(local.path).split('/', 2)
            checkout = parent / folder
            if not checkout.is_dir():
                continue
            anchor = unquote(local.fragment)
            dest = checkout / file
            if not dest.is_file():
                errors.append(f'{key}: missing local {target}')
            elif anchor and len(page(dest).ids.get(anchor, [])) != 1:
                errors.append(f'{key}: local {target} does not resolve to a unique ID')
            html = pinned(checkout, rev, unquote(path))
            if html is None:
                errors.append(f'{key}: {attrs["data-web"]} unavailable in {checkout}')
            elif anchor and html.ids.get(anchor, []) != [int(web.fragment[1:])]:
                errors.append(f'{key}: {attrs["data-web"]} expected unique #{anchor}, '
                              f'found at lines {html.ids.get(anchor, [])}')
            break
        else:
            errors.append(f'{key}: missing checkout for {" or ".join(filter(None, targets))}; '
                          f'cannot check {attrs["data-web"]}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--siblings', type=Path, help='Directory containing sibling checkouts')
    args = parser.parse_args()
    sources = json.loads((BASE / 'course/links.json').read_text())
    errors = []
    expected = expected_refs(sources)
    refs = {}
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
            if name != 'index.html':
                continue
            href = attrs['href']
            if href.split('#')[0].lower().endswith('.md') and not urlsplit(href).scheme:
                errors.append(f'{name}: unexpected Markdown route {href}')
            if 'data-local' not in attrs and 'ref' not in attrs.get('class', '').split():
                continue
            web = attrs.get('data-web')
            if web not in expected:
                errors.append(f'{name}: unrecognized pin for {href}')
                continue
            key, local, alias = expected[web]
            for attr, value in [('href', local), ('data-local', local), ('data-local-alias', alias)]:
                if attrs.get(attr) != value:
                    errors.append(f'{name}: {key} {attr}={attrs.get(attr)!r}, expected {value!r}')
            if not urlsplit(href).path.endswith('.html') and 'download' not in attrs:
                errors.append(f'{name}: non-HTML lesson link {href}')
            refs[web] = key, attrs
    errors.extend(f'index.html: missing {expected[url][0]} {url}' for url in sorted(expected.keys() - refs.keys()))
    if args.siblings and not errors:
        errors.extend(check_siblings(args.siblings, refs))
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'Internal links checked; {len(refs)} distinct pinned references.'
          + (' Sibling paths and pinned fragments checked.' if args.siblings else ''))


if __name__ == '__main__':
    main()
