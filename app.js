
document.getElementById('theme').onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;localStorage.theme=t};
const saved=new Set(JSON.parse(localStorage.saved||'[]'));
function paint(){document.querySelectorAll('.save').forEach(b=>{const on=saved.has(b.dataset.id);b.textContent=on?'★ Saved':'☆ Save';b.classList.toggle('saved',on)})}
document.addEventListener('click',e=>{if(e.target.classList.contains('save')){const id=e.target.dataset.id;saved.has(id)?saved.delete(id):saved.add(id);localStorage.saved=JSON.stringify([...saved]);paint();filter()}});
const q=document.getElementById('q'),type=document.getElementById('type'),so=document.getElementById('savedOnly');
if(q){const p=new URLSearchParams(location.search).get('q');if(p)q.value=p}
function filter(){if(!q)return;let n=0;document.querySelectorAll('.card').forEach(c=>{const ok=(!q.value||c.dataset.search.includes(q.value.toLowerCase()))&&(!type.value||c.dataset.type===type.value)&&(!so.checked||saved.has(c.querySelector('.save').dataset.id));c.hidden=!ok;if(ok)n++});
const cnt=document.getElementById('count'),emp=document.getElementById('empty');if(cnt)cnt.textContent=n+' shown';if(emp)emp.hidden=n>0}
[q,type,so].forEach(el=>el&&el.addEventListener('input',filter));
function deadlines(){document.querySelectorAll('[data-deadline]').forEach(el=>{if(el.dataset.done)return;el.dataset.done=1;const d=Math.ceil((new Date(el.dataset.deadline+'T23:59:59')-new Date())/864e5);el.textContent+=d<0?' — closed':d===0?' — closes today':` — ${d} days left`})}
paint();filter();deadlines();
/* --- Opportunities API: fetch api/opportunities.json, cache, fallback data.json, then static HTML --- */
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function cardHTML(r){const ke=r.kenya||r.country==='Kenya';
const dl=r.deadline?`<span class="deadline" data-deadline="${esc(r.deadline)}">⏳ Closes ${esc(r.deadline)}</span>`:r.window?`<span>🗓 ${esc(r.window)} <small>(typical window, unconfirmed)</small></span>`:'<span>🗓 Check official site for dates</span>';
return `<article class="card" data-search="${esc((r.name+' '+r.type+' '+r.country+' '+r.levels+' '+r.funding).toLowerCase())}" data-type="${esc(r.type)}"><span class="tag">${esc(r.type)}</span>${ke?'<span class="tag ke">🇰🇪 Kenya</span>':''}<h3><a href="opportunity/${esc(r.id)}.html">${esc(r.name)}</a></h3><p>${esc((r.description||'').slice(0,180))}</p><p class="meta">📍 ${esc(r.country||'Multiple / see official site')} · 🎓 ${esc(r.levels)}<br>💰 ${esc(r.funding)}<br>${dl}</p><div class="actions"><a class="btn" href="opportunity/${esc(r.id)}.html">View details</a><button class="save" data-id="${esc(r.id)}">☆ Save</button></div></article>`}
function applyFilter(rows,f){if(f==='kenya')return rows.filter(r=>r.kenya||r.country==='Kenya');
if(f==='closing')return rows.filter(r=>r.deadline).sort((a,b)=>a.deadline.localeCompare(b.deadline));
if(f==='Internship')return rows.filter(r=>r.type.includes('Internship'));
if(f&&f!=='all')return rows.filter(r=>r.type===f);return rows}
function renderAPI(rows,src,updated){const g=document.getElementById('grid');if(!g||!Array.isArray(rows)||!rows.length)return false;
g.innerHTML=applyFilter(rows,g.dataset.apiFilter).map(cardHTML).join('');
const st=document.getElementById('apiStatus');if(st)st.textContent=`· List updated ${updated||''} (${src})`;
paint();filter();deadlines();return true}
async function loadAPI(){const g=document.getElementById('grid');if(!g)return;
const KEY='fundedpath_api_v1';
try{const c=JSON.parse(localStorage.getItem(KEY)||'null');
if(c&&c.rows)renderAPI(c.rows,'cached',c.updated)}catch(e){}
for(const url of ['api/opportunities.json','data.json']){
try{const res=await fetch(url,{headers:{Accept:'application/json'}});if(!res.ok)continue;
const j=await res.json();const rows=Array.isArray(j)?j:j.data;const updated=j.meta?.updated_at?.slice(0,10)||'';
if(renderAPI(rows,'live API',updated)){try{localStorage.setItem(KEY,JSON.stringify({rows,updated,at:Date.now()}))}catch(e){}return}}catch(e){}}
const st=document.getElementById('apiStatus');if(st&&!st.textContent)st.textContent='· Showing saved list (offline)'}
loadAPI();
if('serviceWorker' in navigator){addEventListener('load',()=>navigator.serviceWorker.register((location.pathname.includes('/opportunity/')?'../':'')+'sw.js').catch(()=>{}))}
let deferredInstall;addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredInstall=e;const b=document.getElementById('installBtn');if(b)b.hidden=false});
const ib=document.getElementById('installBtn');if(ib)ib.onclick=async()=>{if(!deferredInstall)return;deferredInstall.prompt();await deferredInstall.userChoice;deferredInstall=null;ib.hidden=true};
