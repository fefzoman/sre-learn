const $ = selector => document.querySelector(selector);
const all = selector => Array.from(document.querySelectorAll(selector));
const key = 'sre-course-v2', oldWeekly = 'sre-course-v1', oldDaily = 'sre-foundations-v1';
const weeks = all('.record'), days = all('.day'), boxes = all('.block input');
const menuLinks = all('[data-week]'), refs = all('.ref');
const statuses = Array.from(weeks[0].querySelector('select').options, o => o.value);
const number = i => String(i+1).padStart(2,'0');
let notificationTimer;
function message(text) {
  clearTimeout(notificationTimer);
  $('#message').textContent = text;
  notificationTimer = setTimeout(() => { $('#message').textContent = ''; }, 8000);
}

function state() {
  return {
    key, mode: $('#mode').value,
    weeks: weeks.map(w => [w.querySelector('select').value, w.querySelector('textarea').value]),
    blocks: boxes.map(b => b.checked),
    notes: days.map(d => d.querySelector('textarea').value)
  };
}

function validate(value) {
  if (!value) throw Error();
  const kind = value.key || value.version;
  const array = (a, size, check) => Array.isArray(a) && a.length === size && a.every(check);
  const modes = kind === key ? ['web','local','offline'] : ['web','local'];
  if (![key,oldWeekly,oldDaily].includes(kind) || !modes.includes(value.mode)) throw Error();
  if (kind !== oldDaily && !array(value.weeks,12, pair =>
      Array.isArray(pair) && pair.length === 2 && statuses.includes(pair[0]) && typeof pair[1] === 'string')) throw Error();
  const count = kind === oldDaily ? 24 : 72;
  if (kind !== oldWeekly && (!array(value.notes,count,t => typeof t === 'string') ||
      !array(value.blocks,count*3,b => typeof b === 'boolean'))) throw Error();
  return kind;
}

function restore(value, preserveMode=false) {
  const kind = validate(value);
  if (!preserveMode) $('#mode').value = value.mode === 'web' ? 'local' : value.mode;
  if (kind !== oldDaily) value.weeks.forEach(([status,note],i) => {
    weeks[i].querySelector('select').value = status;
    weeks[i].querySelector('textarea').value = note;
  });
  if (kind !== oldWeekly) {
    value.blocks.forEach((checked,i) => { boxes[i].checked = checked; });
    value.notes.forEach((note,i) => { days[i].querySelector('textarea').value = note; });
  }
}

function render() {
  const x = state();
  let passed = 0, first = -1;
  $('#list').replaceChildren();
  x.weeks.forEach(([status,note],i) => {
    const ok = status === 'PASS';
    if (ok) passed++;
    else if (first === -1) first = i;
    menuLinks[i].classList.toggle('passed',ok);
    const a = document.createElement('a');
    a.href = menuLinks[i].href;
    a.textContent = menuLinks[i].textContent.slice(0,2)+' · '+menuLinks[i].textContent.slice(2)+' — '+status;
    $('#list').append(a);
    weeks[i].querySelector('.paper').textContent = status+' '+note;
  });
  days.forEach((d,i) => {
    const done = x.blocks.slice(3*i,3*i+3).filter(Boolean).length;
    d.querySelector('summary span').textContent = done === 3 ? '✓' : done+'/3';
    d.querySelector('.paper').textContent = x.notes[i];
  });
  $('#score').textContent = passed+' / 12 passed';
  $('progress').value = passed;
  const link = $('#resume');
  if (first < 0) {
    link.href = '#finish';
    link.textContent = 'Final assessment →';
  } else {
    const tasks = x.blocks.slice(first*18,first*18+18);
    const pending = tasks.indexOf(false);
    const day = first*6+1+Math.floor(pending/3);
    link.href = pending < 0 ? '#week-'+number(first)+'-pass' : '#day-'+day;
    link.textContent = pending < 0 ? 'Assess week '+number(first)+' →' : 'What to study today · Day '+day+' →';
  }
  refs.forEach(a => {
    const repo = a.dataset.local.split('/')[1];
    const alias = a.dataset.localAlias && document.getElementById(repo)?.value === 'alias';
    a.href = x.mode === 'offline' ? '#offline' : a.dataset[alias ? 'localAlias' : 'local'];
    if (a.dataset.asset) a.toggleAttribute('download', x.mode !== 'offline');
    a.target = x.mode === 'offline' ? '_self' : '_blank';
  });
}

function save() {
  try {
    localStorage.setItem(key,JSON.stringify(state()));
    return true;
  } catch {
    message('Browser storage unavailable. Export your progress before closing.');
    return false;
  }
}

function route() {
  const id = location.hash.slice(1);
  if (id === 'main') { $('#main').focus(); return; }
  const target = document.getElementById(id);
  const current = target?.closest('article') || $('#home');
  all('article').forEach(a => a.classList.toggle('active',a === current));
  all('#course-menu a').forEach(a => {
    if (a.hash === '#'+current.id) a.setAttribute('aria-current','location');
    else a.removeAttribute('aria-current');
  });
  $('aside').classList.remove('show');
  $('#menu').setAttribute('aria-expanded','false');
  const day = target?.closest('.day');
  if (day) day.open = true;
  if (target && target !== current && target.closest('article')) {
    target.scrollIntoView({block:'start'});
    if (day) (target === day ? day.querySelector('summary') : target).focus({preventScroll:true});
  } else {
    window.scrollTo(0,0);
    $('#main').focus({preventScroll:true});
  }
}

$('#menu').onclick = () => $('#menu').setAttribute('aria-expanded',String($('aside').classList.toggle('show')));
window.addEventListener('hashchange',route);
document.addEventListener('click',event => {
  const link = event.target.closest('a[href^="#"]');
  if (link && link.hash === location.hash) { event.preventDefault(); route(); }
});
all('textarea').forEach(t => {
  t.oninput = save;
  t.onchange = render;
});
all('select,.block input').forEach(x => {
  x.onchange = () => { render(); save(); };
});

$('#export').onclick = () => {
  const link = document.createElement('a');
  link.href = URL.createObjectURL(new Blob([JSON.stringify(state(),null,2)],{type:'application/json'}));
  link.download = 'sre-progress.json';
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href),2000);
};
$('#import').onclick = () => $('#file').click();
$('#file').onchange = async event => {
  const file = event.target.files[0];
  if (!file) return;
  try {
    const data = JSON.parse(await file.text());
    const kind = validate(data);
    const scope = kind === oldWeekly ? 'weekly records' : kind === oldDaily ? 'days 1–24' : 'all records';
    if (!confirm('Replace '+scope+' with this backup?')) return;
    restore(data,kind !== key);
    render();
    if (save()) message('Backup restored.');
  } catch { message('Invalid progress file. Current entries kept.'); }
  finally { event.target.value = ''; }
};

let openState = [];
window.onbeforeprint = () => {
  render();
  openState = all('details').map(d => d.open);
  all('details').forEach(d => { d.open = true; });
};
window.onafterprint = () => all('details').forEach((d,i) => { d.open = openState[i]; });
$('#print').onclick = () => window.print();

try {
  const saved = localStorage.getItem(key);
  if (saved) restore(JSON.parse(saved));
  else {
    let migrated = false, invalid = false;
    for (const name of [oldWeekly,oldDaily]) {
      const raw = localStorage.getItem(name);
      if (!raw) continue;
      try { restore(JSON.parse(raw),migrated); migrated = true; }
      catch { invalid = true; }
    }
    if (migrated && !invalid) save();
    if (invalid) message('An earlier record could not be read. Original backups are unchanged.');
  }
} catch { message('No readable local backup. Use Progress to import or export JSON.'); }
render();
route();
