"""Assemble the offline course from its HTML fragments and schedule data."""
import json,sys
from html import escape as e
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def read(p):return (root/p).read_text(encoding='utf-8')
weeks=json.loads(read('course/weeks.json'))
sources=json.loads(read('course/links.json'))
plans=read('course/plan.txt').splitlines()
assert len(weeks)==12 and len(plans)==40
def source(code):
 s=sources[code]
 path=s['name']+'/'+s['path']
 gh='https://github.com/fefzoman/'+s['name']+'/blob/'+s['sha']+'/'+s['path']
 name=s['path'].split('/')[-2] if s['name']=='k8s-learn' else s['path'][s['path'].rfind('/')+4:-5]
 return f'<a class="ref" href="{gh}" data-web="{gh}" data-local="../{path}">{code} · {e(name.replace("-"," "))}</a>'
nav=''
main=''
groups=['Systems and evidence','Operating a platform','Reliability decisions']
for w in weeks:
 n=w['number'];i=int(n)
 if i%4==1:nav+=f'<div class="group eyebrow">0{(i-1)//4+1} &nbsp; {groups[(i-1)//4]}</div>'
 nav+=f'<a href="#week-{n}" data-week="{n}"><span>{n}</span>{e(w["title"])}</a>'
 weekplan=''
 if i<=4:
  weekplan=f'<p>Use the <a href="foundations.html#w{i}">six-day schedule for week {i}</a> and the <a href="foundations.html#lab{i}">combined lab commands</a>. The daily plan includes the precise sections, evidence and failure cases. Fit this theory into Monday’s first reading block.</p>'
 else:
  first,*tracks,last=plans[(i-5)*5:(i-4)*5]
  lab,assessment,deliverable=last.split('|')
  tasks=[t.split('|') for t in tracks]
  weekplan='<p>'+e(first.split('|')[1])+'</p><div class="tasks">'
  for day,j in enumerate(['Monday','Tuesday','Wednesday','Thursday'],1):
   weekplan+=f'<details><summary>{j} · 3 × 2 hours</summary>'+''.join(f'<p><b>{e(t[0])}</b> &nbsp;{e(t[day])}</p>' for t in tasks)+'</details>'
  weekplan+='</div><h3>Friday and Saturday</h3>'+''.join(f'<p><b>{t}</b> &nbsp;{e(body)}</p>' for t,body in [('Integrated lab · 8 h',lab),('Assessment · 2 h',assessment),('Review · 2 h',deliverable)])
 chapter=read('lessons/'+n+'.html')
 lab=read('homelabs/'+n+'.html')
 main+=f'''<article id="week-{n}"><header class="hero"><small class="eyebrow">Week {n} / 12 &nbsp; · &nbsp; 36 hours</small><h1>{e(w["title"])}</h1>
 <div class="links">{''.join(source(k) for k in w['links'])}</div>
 <p class="quiet">Use the linked courses for mechanisms. <a href="{w["reading"]}">Further reading ↗</a></p></header>
 <section class="chapter">{chapter}</section>
 <section class="lab"><small class="eyebrow">Homelab {n}</small><h2>Run the experiment</h2>{lab}</section>
 <section class="chapter"><small class="eyebrow">Practice schedule</small><h2>Six days of work</h2>{weekplan}</section>
 <section class="chapter record"><h2>Record the result</h2><p>Save your prediction, observed evidence, a competing explanation and the recovery check. PASS requires the live exercises in this week's plan.</p>
 <select aria-label="Week {n} status"><option>OPEN</option><option>IN PROGRESS</option><option>SIMULATED</option><option>BLOCKED</option><option>REPEAT</option><option>PASS</option></select><textarea aria-label="Week {n} notes" placeholder="Observed result and evidence path"></textarea><p class="paper"></p></section>
 <footer class="end footer"><a href="#home">Overview</a><a href="#{('week-%02d'%(i+1)) if i<12 else 'finish'}">{'Next week →' if i<12 else 'Final assessment →'}</a></footer></article>'''
result=read('assets/shell.html').replace('<!--NAV-->',nav).replace('<!--LESSONS-->',main).replace('/*STYLE*/',read('assets/course.css')).replace('/*SCRIPT*/',read('assets/course.js'))
if '--check' in sys.argv:
 if result!=read('index.html'):raise SystemExit('index.html is stale. Run make build.')
else:(root/'index.html').write_text(result,encoding='utf-8')
