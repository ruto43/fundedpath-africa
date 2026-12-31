
document.getElementById('theme').onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;localStorage.theme=t};
const saved=new Set(JSON.parse(localStorage.saved||'[]'));
function paint(){document.querySelectorAll('.save').forEach(b=>{const on=saved.has(b.dataset.id);b.textContent=on?'★ Saved':'☆ Save';b.classList.toggle('saved',on)})}
document.addEventListener('click',e=>{if(e.target.classList.contains('save')){const id=e.target.dataset.id;saved.has(id)?saved.delete(id):saved.add(id);localStorage.saved=JSON.stringify([...saved]);paint();filter()}});
const q=document.getElementById('q'),type=document.getElementById('type'),so=document.getElementById('savedOnly');
if(q){const p=new URLSearchParams(location.search).get('q');if(p)q.value=p}
function filter(){if(!q)return;let n=0;document.querySelectorAll('.card').forEach(c=>{const ok=(!q.value||c.dataset.search.includes(q.value.toLowerCase()))&&(!type.value||c.dataset.type===type.value)&&(!so.checked||saved.has(c.querySelector('.save').dataset.id));c.hidden=!ok;if(ok)n++});
document.getElementById('count').textContent=n+' shown';document.getElementById('empty').hidden=n>0}
[q,type,so].forEach(el=>el&&el.addEventListener('input',filter));paint();filter();
document.querySelectorAll('[data-deadline]').forEach(el=>{const d=Math.ceil((new Date(el.dataset.deadline)-new Date())/864e5);el.textContent+=d<0?' — closed':d===0?' — closes today':` — ${d} days left`});
