const $=s=>document.querySelector(s),many=s=>Array.from(document.querySelectorAll(s)),records=many('.record'),key='sre-course-v1';
const state=()=>({key,mode:$('#mode').value,weeks:records.map(r=>[r.querySelector('select').value,r.querySelector('textarea').value])});
function update(){
 const x=state();let n=0,first=null;$('#list').replaceChildren();
 x.weeks.forEach(([status,note],i)=>{
  const w=String(i+1).padStart(2,'0'),link=many('[data-week]')[i],ok=status==='PASS';
  if(ok)n++;else first=first||w;
  link.classList.toggle('passed',ok);
  const a=document.createElement('a');a.href=link.href;a.textContent=w+' · '+status;$('#list').append(a);
  records[i].querySelector('.paper').textContent=status+' '+note;
 });
 $('#score').textContent=n+' / 12 passed';$('progress').value=n;
 $('#resume').href=first?'#week-'+first:'#finish';$('#resume').textContent=first?'Study week '+first+' →':'Final assessment →';
 many('.ref').forEach(a=>a.href=a.dataset[x.mode]);
}
function save(){update();try{localStorage.setItem(key,JSON.stringify(state()))}catch{$('#message').textContent='Local storage unavailable. Export your progress before closing.'}}
function load(x){
 if(x.key!==key||!['web','local'].includes(x.mode)||!Array.isArray(x.weeks)||x.weeks.length!==12||!x.weeks.every(t=>Array.isArray(t)&&t.length===2&&many('.record select option').some(o=>o.value===t[0])&&typeof t[1]==='string'))throw Error();
 $('#mode').value=x.mode;
 x.weeks.forEach(([s,t],i)=>{records[i].querySelector('select').value=s;records[i].querySelector('textarea').value=t});update();
}
function route(){
 const dest=location.hash.slice(1);
 if(dest==='main' && $('article.active'))return;
 const current=many('article').find(x=>x.id===dest)||$('#home');
 many('article').forEach(a=>a.classList.toggle('active',a===current));
 many('nav a').forEach(a=>a.hash==='#'+current.id?a.setAttribute('aria-current','location'):a.removeAttribute('aria-current'));
 $('aside').classList.remove('show');$('#menu').setAttribute('aria-expanded','false');window.scrollTo(0,0);
}
$('#menu').onclick=()=>$('#menu').setAttribute('aria-expanded',String($('aside').classList.toggle('show')));
$('nav').onclick=()=>setTimeout(route,0);window.onhashchange=route;
many('textarea, select').forEach(x=>x.oninput=save);
$('#export').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(state(),null,2)],{type:'application/json'}));a.download='sre-progress.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),2000)};
$('#import').onclick=()=>$('#file').click();
$('#file').onchange=async e=>{const f=e.target.files[0];if(!f)return;try{const x=JSON.parse(await f.text());if(state().weeks.some(([s,t])=>t||s!=='OPEN')&&!confirm('Replace weekly notes and status from this backup?'))return;load(x);save();$('#message').textContent='Backup restored.'}catch{$('#message').textContent='Invalid progress file. Current entries kept.'}finally{e.target.value=''}};
let openState=[];window.onbeforeprint=()=>{openState=many('details').map(d=>d.open);many('details').forEach(d=>d.open=true)};
window.onafterprint=()=>many('details').forEach((d,i)=>d.open=openState[i]);$('#print').onclick=()=>window.print();
try{let data=localStorage.getItem(key);if(data)load(JSON.parse(data))}catch{$('#message').textContent='No readable local backup.'}
update();route();
