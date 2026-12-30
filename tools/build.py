"""Build the browser course and GitHub edition from one set of chapters."""
import json
import re
import sys
from html import escape as e, unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PARTS = [
    ('Define reliability', 'Identify a consumer, measure delivery and agree on acceptable risk.'),
    ('Detect and diagnose', 'Trace a failure, find the capacity limit and decide when to page.'),
    ('Contain failures', 'Plan for lost dependencies, unsafe changes and runaway retries.'),
    ('Recover and operate', 'Restore trustworthy data, handle overload and lead an incident.'),
]
WEEKDAYS = ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat')


def read(path):
    return (ROOT / path).read_text(encoding='utf-8')


def data(name):
    return json.loads(read(f'course/{name}.json'))


weeks, days, sources = map(data, ['weeks', 'days', 'links'])
assert [w['number'] for w in weeks] == [f'{n:02}' for n in range(1, 13)]
assert len(days) == 72 and all(len(day['blocks']) == 3 for day in days)


def source(key, web_only=False):
    info = sources['lessons'][key]
    repo, path = info['name'], info['path']
    revision = sources['revisions'][repo]
    local = f'../{repo}/{path}'
    url = f'https://github.com/fefzoman/{repo}/blob/{revision}/{path}'
    if 'anchor' in info:
        local += '#' + info['anchor']
        url += '#L' + str(info['line'])
    label = e(info['label'])
    if web_only:
        return f'<a href="{e(url)}">{label}</a>'
    alias = sources['aliases'].get(repo)
    alternate = f' data-local-alias="{e(local.replace(repo, alias, 1))}"' if alias else ''
    return (f'<a class="ref" href="{e(url)}" data-web="{e(url)}" '
            f'data-local="{e(local)}"{alternate} target="_blank" rel="noopener">{label}</a>')


def expand(html, web_only=False):
    return re.sub(r'{{(\w+)}}', lambda m: source(m[1], web_only), html)


def refs(keys, web_only=False):
    return ' · '.join(source(k, web_only) for k in keys)


def optional(web_only=False):
    parts = ['<section id="optional"><h2>Optional full courses</h2>',
             '<p>These full paths and 17 extensions do not count toward progress.</p><ul>']
    for repo, rev in sources['revisions'].items():
        extra = [k for k, v in sources['lessons'].items()
                 if v['name'] == repo and 'week' in v and v['week'] is None]
        parts.append(f'<li><a href="https://github.com/fefzoman/{repo}/tree/{rev}">{repo}</a>'
                     + (': ' + refs(extra, web_only) if extra else '') + '</li>')
    return ''.join(parts) + '</ul></section>'


def block_instructions(index, slot, web_only=False):
    day = days[index]
    b = day['blocks'][slot]
    n = f'{index//6+1:02}'
    num = index + 1
    lab = f'#week-{n}-lab'
    theory = f'#week-{n}-theory'
    keys = b.get('excerpts', []) + b['refs']
    start = refs(keys, web_only) if keys else f'<a href="{theory if index % 6 == slot == 0 else lab}">Week {n} starting section</a>'
    excerpts = ''.join(f'<li><strong>{k}</strong> · {e(sources["lessons"][k]["excerpt"])}</li>'
                       for k in b.get('excerpts', []))
    prior = (f'<a href="#day-{num}-block-{slot}">Block {slot} evidence</a>' if slot else
             f'<a href="#day-{index}">Day {index} evidence</a>' if index else 'None; record your initial prediction.')
    dest = (f'day-{num}-block-{slot+2}' if slot < 2 else
            f'day-{num+1}' if index % 6 < 5 else f'week-{n}-pass')
    stop = ('Stop when you can reproduce the requested result against your prediction, '
            'or at 120 min with the failed step and next check recorded.')
    if index % 6 == slot == 0:
        start = f'<a href="{theory}">Opening SRE decision</a> · ' + start
    budget = '15 min reading, 90 min drill, 15 min evidence' if (num, slot) == (72, 0) else ('30 min reading (split among starts), 75 min practice, 15 min evidence')
    return (f'<p><strong>Start:</strong> {start} · <a href="{lab}">Offline practice and controls</a></p>'
            + (f'<ul>{excerpts}</ul><p>Use only these sections; apply the evidence to the task below, '
               'not a separate sibling submission.</p>' if excerpts else '')
            + f'<p><strong>Bring:</strong> {prior} <strong>Budget:</strong> {budget}.</p>'
              f'<p><strong>Task:</strong> {e(b["task"])}</p><p><strong>Stop:</strong> {stop}</p>'
              f'<p><strong>Save:</strong> Record this block’s inputs, result and status in the day record. '
              f'{e(day["evidence"])} <a href="#{dest}">Next action →</a></p>')


def day_html(index, n):
    day = days[index]
    num, weekday = index + 1, index % 6
    title = f'{WEEKDAYS[weekday]} · Day {num} · {e(day["title"])}'
    parts = [f'<details class="day" id="day-{num}"><summary>{title} <span>0/3</span></summary>']
    parts.append(f'<p><a href="#week-{n}-days">This week’s SRE assignment</a> · <a href="#week-{n}-lab">Lab commands</a></p>')
    if weekday == 0:
        parts.append(f'<p>Begin with <a href="#week-{n}">the chapter</a>. Write a prediction before opening the answer.</p>')
    for slot, block in enumerate(day['blocks']):
        parts.append(f'''<div class="block" id="day-{num}-block-{slot+1}" tabindex="-1"><label><input type="checkbox">
            <strong>Block {slot+1} · {e(block['label'])} · 2 h</strong></label>
            {block_instructions(index, slot)}</div>''')
    dest = f'day-{num+1}' if weekday < 5 else f'week-{n}-pass'
    name = 'Next day' if weekday < 5 else 'Assess this week'
    parts.append(f'''<p><strong>Evidence</strong> · {e(day["evidence"])}</p>
        <textarea aria-label="Day {num} evidence" placeholder="Prediction, observation, recovery and evidence path"></textarea>
        <p class="paper"></p><a href="#{dest}">{name} →</a></details>''')
    return '\n'.join(parts)


def reader():
    nav, path, chapters = [], [], []
    for i, w in enumerate(weeks):
        n, title = w['number'], e(w['title'])
        part, aim = PARTS[i//3]
        if i % 3 == 0:
            nav.append(f'<div class="group eyebrow">{part}</div>')
            path.append(f'<section class="part"><small class="eyebrow">Part {i//3+1}</small><h3>{part}</h3><p>{aim}</p>')
        nav.append(f'<a href="#week-{n}" data-week="{n}"><span>{n}</span>{e(w["short"])}</a>')
        path.append(f'''<a class="row" href="#week-{n}"><span>{n}</span>
            <div><strong>{title}</strong><small>{e(w['deliverable'])}</small></div></a>''')
        if i % 3 == 2:
            path.append('</section>')
        prior = f'week-{i:02}' if i else 'setup'
        following = f'week-{i+2:02}' if i < 11 else 'finish'
        next_text = weeks[i+1]['title'] if i < 11 else 'Final assessment'
        day = 6*i+1
        plan = '\n'.join(day_html(j, n) for j in range(day-1, day+5))
        checkpoint = expand(read('course/checkpoint.html')) if i == 3 else ''
        chapters.append(f'''<article id="week-{n}">
<header class="hero"><small class="eyebrow">Part {i//3+1} · {part} / Week {n} of 12</small>
<h1>{title}</h1><p class="lede">{e(w['question'])}</p>
<p><strong>This week’s result</strong> · {e(w['deliverable'])}</p>
<div class="jump"><a href="#week-{n}-theory">Lesson</a><a href="#week-{n}-days">Six study days</a>
<a href="#week-{n}-lab">Lab commands</a><a href="#week-{n}-pass">Assessment</a></div></header>
<section class="chapter theory" id="week-{n}-theory">{read(f'lessons/{n}.html')}
<p class="quiet"><a href="{w['reading']}" target="_blank" rel="noopener">Further reading ↗</a></p>
<a class="primary" href="#week-{n}-days">Begin practice · Day {day} →</a></section>
<section class="chapter" id="week-{n}-days"><small class="eyebrow">Practice · 36 hours</small>
<h2>Six study days</h2><p>Monday starts with the chapter. Work on this decision throughout the week and check each block after recording evidence.</p>
<h3>{e(w['assignment'])}</h3><p>{e(w['application'])}</p><p><a href="#week-{n}-lab">Lab commands ↓</a></p>
{plan}
<details class="references"><summary>Supporting lessons for this week</summary><p>{refs(w["links"])}</p></details>
</section>
<section class="lab" id="week-{n}-lab"><small class="eyebrow">Homelab {n} · Start in the repository root</small>
<h2>Run the experiment</h2>{expand(read(f'homelabs/{n}.html'))}
<a href="#week-{n}-days">Return to the study days ↑</a></section>
<section class="chapter record" id="week-{n}-pass"><small class="eyebrow">Assessment</small>
<h2>What you must demonstrate</h2><p>{e(w["criteria"])}</p>{checkpoint}
<p>Use PASS for demonstrated results. Mark a model-only substitute SIMULATED and an unavailable prerequisite BLOCKED. Note which evidence is still missing.</p>
<label>Week {n} <select aria-label="Week {n} status"><option>OPEN</option><option>IN PROGRESS</option><option>SIMULATED</option><option>BLOCKED</option><option>REPEAT</option><option>PASS</option></select></label>
<textarea aria-label="Week {n} notes" placeholder="Decision, evidence path and what to retest"></textarea><p class="paper"></p>
<p>{e(w["bridge"])}</p><a class="primary" href="#{following}">{e(next_text)} →</a></section>
<footer class="footer"><a href="#{prior}">← {'Previous chapter' if i else 'Lab setup'}</a><a href="#path">Curriculum</a></footer></article>''')
    html = read('assets/shell.html')
    for key, value in [('NAV', nav), ('PATH', path), ('LESSONS', chapters), ('SETUP', [expand(read('course/setup.html'))]), ('OPTIONAL', [optional()])]:
        html = html.replace(f'<!--{key}-->', '\n'.join(value))
    return html.replace('/*STYLE*/', read('assets/course.css')).replace('/*SCRIPT*/', read('assets/course.js'))


def markdown(html):
    """Use plain Markdown headings and fences, retaining GitHub-safe HTML tables."""
    html = expand(html, True)
    html = re.sub(r'<div[^>]*>|</div>', '', html)
    html = re.sub(r'<h([23])>(.*?)</h\1>', lambda m: '\n'+'#'*(int(m[1])+1)+' '+m[2]+'\n\n', html)
    html = re.sub(r'<pre><code[^>]*>(.*?)</code></pre>',
                  lambda m: '\n\n```bash\n'+unescape(m[1]).rstrip()+'\n```\n\n', html, flags=re.S)
    html = re.sub(r'(</p>|</table>|</details>|</ol>)', r'\1\n\n', html)
    html = html.replace('</p>\n\n</details>', '</p></details>')
    return re.sub(r'\n{3,}', '\n\n', html).strip()


def handbook():
    pages = ['# Site reliability engineering for a data service',
             '**[What to study today](#day-1)** · [First SRE decision](#week-01-theory)',
             'A buyer needs a correct report every ten minutes. Start with the service promise. End by leading a timed incident and proving the data is safe again.',
             'Read each lesson, answer its question, then use the six-day plan and lab together. Open the downloaded **index.html** for checkboxes, daily notes and local lesson links. Both editions use the same material. [Setup and requirements](README.md) · [Lab profiles](#setup)']
    for i, (part, aim) in enumerate(PARTS):
        pages.append(f'**Part {i+1} · {part}** — {aim}')
        pages.append('\n'.join(f'- [{w["number"]} · {w["title"]}](#week-{w["number"]})' for w in weeks[i*3:i*3+3]))
    pages += ['<a id="setup"></a>', '## Prepare your lab', markdown(read('course/setup.html')), '<a id="offline"></a>', markdown(optional(True))]
    for i, w in enumerate(weeks):
        n = w['number']
        pages += [f'<a id="week-{n}"></a>', f'## {n} · {w["title"]}', f'**{w["question"]}**',
                  f'**This week’s result** · {w["deliverable"]}', f'<a id="week-{n}-theory"></a>', markdown(read(f'lessons/{n}.html')),
                  f'[Further reading]({w["reading"]})', '### Six study days',
                  'Start Monday with the chapter. Each block takes two hours. Use the command sheet below as you work.',
                  '**'+w['assignment']+'**', w['application']]
        for j, day in enumerate(days[6*i:6*i+6]):
            index = 6*i+j
            pages.append(f'<a id="day-{index+1}"></a>\n\n**{WEEKDAYS[j]} · Day {index+1} · {day["title"]}**')
            for slot, b in enumerate(day['blocks']):
                pages.append(f'<a id="day-{index+1}-block-{slot+1}"></a>\n\n'
                             f'**Block {slot+1} · {b["label"]} · 2 h**\n\n'
                             + markdown(block_instructions(index, slot, True)))
        pages += ['Supporting lessons · '+refs(w['links'], True), f'<a id="week-{n}-lab"></a>', '### Homelab',
                  'Start in the repository root unless the command sheet specifies another directory.', markdown(read(f'homelabs/{n}.html')),
                  f'<a id="week-{n}-pass"></a>', '### Assessment', w['criteria']]
        if i == 3:
            pages.append(markdown(read('course/checkpoint.html')))
        dest = f'week-{i+2:02}' if i < 11 else 'final-assessment'
        pages.extend([w['bridge'], f'[Contents](#site-reliability-engineering-for-a-data-service) · [Continue →](#{dest})'])
    final = read('assets/shell.html').split('<article id="finish">')[1].split('</article>')[0]
    pages.extend(['## Final assessment', markdown(final.split('</h1>')[1])])
    return '\n\n'.join(pages)+'\n'


for filename, output in [('index.html', reader()), ('CURRICULUM.md', handbook())]:
    if '--check' in sys.argv:
        if output != read(filename):
            raise SystemExit(f'{filename} is stale. Run make build.')
    else:
        (ROOT / filename).write_text(output, encoding='utf-8')
