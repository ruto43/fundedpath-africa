
document.getElementById('theme').onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;localStorage.theme=t};
const saved=new Set(JSON.parse(localStorage.saved||'[]'));
function paint(){document.querySelectorAll('.save').forEach(b=>{const on=saved.has(b.dataset.id);b.textContent=on?'★ Saved':'☆ Save';b.classList.toggle('saved',on)})}
document.addEventListener('click',e=>{if(e.target.classList.contains('save')){const id=e.target.dataset.id;saved.has(id)?saved.delete(id):saved.add(id);localStorage.saved=JSON.stringify([...saved]);paint();filter()}});
const q=document.getElementById('q'),type=document.getElementById('type'),so=document.getElementById('savedOnly'),fromEl=document.getElementById('from');
const params=new URLSearchParams(location.search);if(q&&params.get('q'))q.value=params.get('q');if(fromEl)fromEl.value=params.get('from')||localStorage.fromCountry||'';if(type&&params.get('type'))type.value=params.get('type');function syncURL(){const u=new URL(location.href);[['q',q?.value],['type',type?.value],['from',fromEl?.value]].forEach(([k,v])=>v?u.searchParams.set(k,v):u.searchParams.delete(k));history.replaceState(null,'',u);if(fromEl)localStorage.fromCountry=fromEl.value}
function fromOK(c){const f=fromEl?.value;if(!f)return true;const scope=c.dataset.scope,elig=(c.dataset.eligible||'').split(' ');if(f==='KE')return elig.includes('KE')||scope==='africa'||scope==='global';return scope==='africa'||scope==='global'}function filter(){syncURL();if(!document.querySelector('.card'))return;let n=0;const today=new Date().toISOString().slice(0,10);document.querySelectorAll('.card').forEach(c=>{const expired=c.dataset.deadline&&c.dataset.deadline<today;const ok=!expired&&(!q||!q.value||(c.dataset.search||'').includes(q.value.toLowerCase()))&&(!type||!type.value||c.dataset.type===type.value)&&(!so||!so.checked||saved.has(c.querySelector('.save')?.dataset.id))&&fromOK(c);c.hidden=!ok;if(ok)n++});
const cnt=document.getElementById('count'),emp=document.getElementById('empty');if(cnt)cnt.textContent=n+' shown';if(emp)emp.hidden=n>0}
[q,type,so,fromEl].forEach(el=>el&&el.addEventListener('input',filter));
function deadlines(){document.querySelectorAll('.deadline[data-deadline]').forEach(el=>{if(el.dataset.done||!el.dataset.deadline)return;const t=new Date(el.dataset.deadline+'T23:59:59');if(isNaN(t))return;el.dataset.done=1;const d=Math.ceil((t-new Date())/864e5);el.textContent+=d<0?' — closed':d===0?' — closes today':d===1?' — 1 day left':` — ${d} days left`})}
paint();filter();deadlines();
/* --- Opportunities API: fetch api/opportunities.json, cache, fallback data.json, then static HTML --- */
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function cardHTML(r){const ke=r.kenya||r.country==='Kenya';
const dl=r.deadline?`<span class="deadline" data-deadline="${esc(r.deadline)}">⏳ Closes ${esc(r.deadline)}</span>`:r.window?`<span>🗓 ${esc(r.window)} <small>(typical window, unconfirmed)</small></span>`:'<span>🗓 Check official site for dates</span>';
const flags=((r.host_flag_svgs&&r.host_flag_svgs.length)?r.host_flag_svgs:['flags/xx.svg']).slice(0,4).map(s=>`<img class="flagIcon" src="${esc(s)}" alt="" width="24" height="16" loading="lazy">`).join('');
const urg=r.deadline?(()=>{const d=Math.ceil((new Date(r.deadline+'T23:59:59')-new Date())/864e5);return isNaN(d)?'':d<=14?' urgent':d<=30?' soon':''})():'';
return `<article class="card${urg}" data-region="${esc(r.region||'Global / beyond Africa')}" data-search="${esc((r.name+' '+r.type+' '+r.country+' '+(r.host_country||'')+' '+r.levels+' '+r.funding).toLowerCase())}" data-type="${esc(r.type)}" data-eligible="${esc((r.eligible_country_codes||[]).join(' '))}" data-scope="${esc(r.eligibility_scope||'unknown_check_official')}" data-deadline="${esc(r.deadline||'')}"><span class="tag">${esc(r.type)}</span> <span class="tag flag" title="Offering / host country">${flags} ${esc(r.host_country||r.country||'Multiple / see official site')}</span><h3><a href="opportunity/${esc(r.id)}.html">${esc(r.name)}</a></h3><p>${esc((r.description||'').slice(0,180))}</p><p class="meta">${flags} ${esc(r.host_country||r.country||'Multiple / see official site')} · 🎓 ${esc(r.levels)}<br>💰 ${esc(r.funding)}<br>${dl}</p><div class="actions"><a class="btn" href="opportunity/${esc(r.id)}.html">View details</a><button class="save" data-id="${esc(r.id)}">☆ Save</button></div></article>`}
function applyFilter(rows,f){if(f==='kenya')return rows.filter(r=>r.kenya||r.country==='Kenya');
if(f==='closing')return rows.filter(r=>r.deadline).sort((a,b)=>a.deadline.localeCompare(b.deadline));
if(f==='Internship')return rows.filter(r=>r.type.includes('Internship'));
if(f&&f!=='all')return rows.filter(r=>r.type===f);return rows}
function renderAPI(rows,src,updated){const g=document.getElementById('grid');if(!g||!Array.isArray(rows)||!rows.length)return false;
g.innerHTML=applyFilter(rows,g.dataset.apiFilter).map(cardHTML).join('');
const st=document.getElementById('apiStatus');if(st)st.textContent=`· List updated ${updated||''} (${src})`;
paint();filter();deadlines();return true}
async function loadAPI(){const g=document.getElementById('grid');if(!g)return;
const KEY='fundedpath_api_v3';
try{const c=JSON.parse(localStorage.getItem(KEY)||'null');
if(c&&c.rows)renderAPI(c.rows,'cached',c.updated)}catch(e){}
for(const url of ['api/v1/opportunities.json','api/opportunities.json','data.json']){
try{const res=await fetch(url,{headers:{Accept:'application/json'}});if(!res.ok)continue;
const j=await res.json();const rows=Array.isArray(j)?j:j.data;const updated=j.meta?.updated_at?.slice(0,10)||'';
if(renderAPI(rows,'live API',updated)){try{localStorage.setItem(KEY,JSON.stringify({rows,updated,at:Date.now()}))}catch(e){}return}}catch(e){}}
const st=document.getElementById('apiStatus');if(st&&!st.textContent)st.textContent='· Showing saved list (offline)'}
document.querySelectorAll('.regionChip').forEach(ch=>ch.onclick=()=>{const on=ch.classList.contains('on');document.querySelectorAll('.regionChip').forEach(c=>c.classList.remove('on'));let n=0;document.querySelectorAll('#grid .card').forEach(c=>{c.hidden=!on&&c.dataset.region!==ch.dataset.region;if(!c.hidden)n++});if(!on)ch.classList.add('on');const e=document.getElementById('empty');if(e)e.hidden=n>0;const note=document.getElementById('regionNote');if(note)note.firstChild.textContent=on?'Tap a region to filter closing-soon opportunities below. ':ch.dataset.region+': '+n+' closing soon. '});
loadAPI();
if('serviceWorker' in navigator){addEventListener('load',()=>{navigator.serviceWorker.register((location.pathname.includes('/opportunity/')?'../':'')+'sw.js').then(r=>r.update()).catch(()=>{});let swReloaded=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(swReloaded)return;swReloaded=true;location.reload()})})}
let deferredInstall;addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredInstall=e;const b=document.getElementById('installBtn');if(b)b.hidden=false});
const ib=document.getElementById('installBtn');if(ib)ib.onclick=async()=>{if(!deferredInstall)return;deferredInstall.prompt();await deferredInstall.userChoice;deferredInstall=null;ib.hidden=true};
