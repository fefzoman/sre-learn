"""Validate course navigation and optionally every installed sibling path and anchor."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import functools,json
base=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('--siblings',type=Path,help='Folder containing linux, c-learn and k8s-learn')
a=p.parse_args()
class Page(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.links=[];self.repeats=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d:
            if d['id'] in self.ids:self.repeats.append(d['id'])
            self.ids.add(d['id'])
        if tag=='a' and 'href' in d:self.links.append(d)
@functools.lru_cache(None)
def page(path):
    x=Page();x.feed(path.read_text());return x
errors=[];refs=set()
def check(path,fragment):
    if not path.is_file():errors.append('Missing '+str(path))
    elif fragment and unquote(fragment) not in page(path).ids:errors.append('Missing anchor '+str(path)+'#'+fragment)
for name in ['index.html','foundations.html']:
    f=base/name;parsed=page(f)
    if parsed.repeats:errors.append(str(parsed.repeats))
    for attrs in parsed.links:
        u=urlsplit(attrs['href'])
        if not u.scheme:check(base/u.path if u.path else f,u.fragment)
        if 'data-local' not in attrs:continue
        local=urlsplit(attrs['data-local'])
        _,repo,relative=local.path.split('/',2)
        if repo not in ('linux','c-learn','k8s-learn') or not u.path.startswith('/fefzoman/'+repo+'/blob/') or not u.path.endswith('/'+relative):
            errors.append('Inconsistent target '+attrs['href'])
        refs.add(local.path+('#'+local.fragment if local.fragment else ''))
        if a.siblings:check(a.siblings/repo/relative,local.fragment)
if errors:raise SystemExit('\n'.join(errors))
print('Internal links checked.',len(refs),'distinct sibling references.', 'Sibling paths and anchors passed.' if a.siblings else 'Use --siblings DIR to verify external checkouts.')
