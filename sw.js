const C='fundedpath-v11';
const CORE=['./','./index.html','./opportunities.html','./kenya.html','./closing-soon.html','./accelerator.html','./offline.html','./style.css','./app.js','./logo.webp','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png','./flags/ke.svg','./flags/xx.svg','./api/v1/opportunities.json'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>Promise.allSettled(CORE.map(u=>c.add(u)))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
 if(e.request.method!=='GET')return;
 const u=new URL(e.request.url);
 if(u.origin!==location.origin)return; // never cache GA/third-party
 const api=/\/(api\/|data\.json)/.test(u.pathname);
 const nav=e.request.mode==='navigate';
 e.respondWith(fetch(e.request).then(r=>{
   if(r.ok){const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));}
   return r;
 }).catch(async()=>{
   const m=await caches.match(e.request,{ignoreSearch:nav});
   if(m)return m;
   if(api)return new Response(JSON.stringify({meta:{offline:true},data:[]}),{headers:{'Content-Type':'application/json'}});
   if(nav)return caches.match('./offline.html');
   return Response.error();
 }));
});
