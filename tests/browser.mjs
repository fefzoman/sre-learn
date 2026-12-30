// Run against a disposable Chromium profile with remote debugging enabled.
import assert from 'node:assert/strict';
import {readFile, mkdir, mkdtemp, rm} from 'node:fs/promises';
import {resolve} from 'node:path';
import {pathToFileURL} from 'node:url';

const port = process.argv[2];
const [target] = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
const socket = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve, reject) => {
  socket.onopen = resolve;
  socket.onerror = reject;
});
const pending = new Map();
let id = 0;
socket.onmessage = ({data}) => {
  const message = JSON.parse(data);
  if (message.id) pending.get(message.id)(message);
};
async function cmd(method, params = {}) {
  const request = ++id;
  socket.send(JSON.stringify({id: request, method, params}));
  const message = await new Promise(resolve => pending.set(request, resolve));
  pending.delete(request);
  assert.ok(!message.error, JSON.stringify(message.error));
  return message.result;
}
async function js(expression) {
  const result = await cmd('Runtime.evaluate', {expression, returnByValue: true, awaitPromise: true});
  assert.ok(!result.exceptionDetails, JSON.stringify(result.exceptionDetails));
  return result.result.value;
}
async function until(check) {
  for (let n = 0; n < 80; n++) {
    if (await check()) return;
    await new Promise(resolve => setTimeout(resolve, 25));
  }
  assert.fail('Condition not met');
}
const course = pathToFileURL(resolve('index.html')).href;
await mkdir('local-evidence', {recursive:true});
const downloads = await mkdtemp(resolve('local-evidence/browser-downloads-'));
try {
  await cmd('Page.navigate', {url: course});
  await until(() => js("typeof state === 'function' && document.querySelector('#home.active') !== null"));
  assert.equal(await js("state().mode"), 'local');
  await js("localStorage.clear(); restore({key,mode:'web',weeks:weeks.map(()=>['OPEN','']),blocks:boxes.map(()=>false),notes:days.map(()=>'')}); render()");
  assert.equal(await js("document.querySelector('#resume').hash"), '#day-1');
  assert.deepEqual(await js(`(() => {
    const links = ['C03 · expressions','DK17 · Health and recovery','CI12 · Deployment patterns','PERF17 · Autoscaling']
      .map(label => refs.find(a => a.textContent === label));
    const hrefs = () => links.map(a => a.getAttribute('href'));
    const mode = value => { $('#mode').value = value; render(); return hrefs(); };
    if (state().mode !== 'local' || refs.some(a => a.getAttribute('href') !== a.dataset.local))
      throw Error('Legacy web preferences must open local HTML');
    if (refs.some(a => !a.hasAttribute('download') && !a.pathname.endsWith('.html')))
      throw Error('Expected HTML lessons and downloadable lab inputs');
    const canonical = mode('local');
    $('#c-learn').value = $('#perfomance-learn').value = 'alias';
    const aliases = mode('local');
    if (mode('offline').some(href => href !== '#offline') || links.some(a => a.target !== '_self'))
      throw Error('Expected same-tab offline fallback');
    $('#c-learn').value = $('#perfomance-learn').value = '';
    mode('local');
    return [canonical, aliases];
  })()`), [
    ['../c-learn/lessons/03-expressions.html', '../docker-learn/index.html#DK17-lab',
      '../cicd-learn/index.html#CI12-lab', '../perfomance-learn/index.html#PERF17-lab'],
    ['../C-lern/lessons/03-expressions.html', '../docker-learn/index.html#DK17-lab',
      '../cicd-learn/index.html#CI12-lab', '../performance-learn/index.html#PERF17-lab'],
  ]);
  const routes = await js(`(async () => {
    for (let i=1;i<=72;i++) {
      location.hash = 'day-'+i;
      route();
      const d = document.getElementById('day-'+i);
      if (!d.open || !d.closest('article').classList.contains('active') ||
          document.activeElement !== d.querySelector('summary')) return i;
    }
    return 0;
  })()`);
  assert.equal(routes, 0);
  await js("location.hash = 'day-72-block-2'; route()");
  assert.equal(await js('document.activeElement.id'), 'day-72-block-2');
  await cmd('Emulation.setDeviceMetricsOverride', {width:390,height:844,deviceScaleFactor:1,mobile:true});
  await js("location.hash = 'home'");
  await until(() => js("document.querySelector('#home').classList.contains('active')"));
  assert.equal(await js("innerWidth"), 390);
  await js("document.querySelector('#menu').focus()");
  await cmd('Input.dispatchKeyEvent', {type:'keyDown', key:'Enter', code:'Enter', text:'\r', windowsVirtualKeyCode:13});
  await cmd('Input.dispatchKeyEvent', {type:'keyUp', key:'Enter', windowsVirtualKeyCode:13});
  assert.equal(await js("document.querySelector('#menu').getAttribute('aria-expanded')"), 'true');
  assert.equal(await js('document.documentElement.scrollWidth <= innerWidth'), true);
  await cmd('Emulation.clearDeviceMetricsOverride');
  await js(`localStorage.clear();
    localStorage.setItem('sre-course-v1', JSON.stringify({key:'sre-course-v1',mode:'web',
      weeks:Array.from({length:12}, (_,i)=>[i?'OPEN':'IN PROGRESS',i?'':'legacy week'])}));
    localStorage.setItem('sre-foundations-v1', JSON.stringify({key:'sre-foundations-v1',mode:'local',
      notes:Array.from({length:24}, (_,i)=>i?'':'legacy day'),
      blocks:Array.from({length:72}, (_,i)=>i<3)}));`);
  await cmd('Page.reload');
  await until(() => js("typeof state === 'function' && state().notes[0] === 'legacy day'"));
  assert.equal(await js("state().weeks[0][1]"), 'legacy week');
  assert.equal(await js("document.querySelector('#resume').hash"), '#day-2');
  await cmd('Browser.setDownloadBehavior', {behavior:'allow', downloadPath:downloads});
  await js("location.hash = 'settings'; route(); document.querySelector('#export').click()");
  let backup;
  await until(async () => {
    try { backup = JSON.parse(await readFile(resolve(downloads,'sre-progress.json'), 'utf8')); }
    catch { return false; }
    return true;
  });
  assert.equal(backup.blocks.length, 216);
  assert.equal(backup.notes[0], 'legacy day');
  await js(`(async () => {
    const file = document.querySelector('#file');
    const importText = async text => {
      const dt = new DataTransfer();
      dt.items.add(new File([text], 'restore.json'));
      file.files = dt.files;
      await file.onchange({target:file});
    };
    window.confirm = () => true;
    document.querySelector('.day textarea').value = 'changes';
    await importText('{bad');
    if (state().notes[0] !== 'changes') throw Error('Invalid backup overwrote record');
    await importText(${JSON.stringify(JSON.stringify(backup))});
    if (state().notes[0] !== 'legacy day') throw Error('Valid backup not restored');
  })()`);
  console.log('Browser: 72 routes, block focus, mobile keyboard menu, legacy resume, download and import passed.');
} finally {
  socket.close();
  await rm(downloads, {recursive:true, force:true});
}
