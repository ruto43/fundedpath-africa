const C='fundedpath-v2';const CORE=['./','./index.html','./opportunities.html','./kenya.html','./closing-soon.html','./offline.html','./style.css','./app.js','./logo.webp','./manifest.webmanifest','./icons/icon-192.png','./icons/icon-512.png','./api/opportunities.json','./data.json'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;
const api=/\/(api\/|data\.json)/.test(new URL(e.request.url).pathname);
e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r}).catch(()=>caches.match(e.request).then(m=>m||(api?new Response(JSON.stringify({meta:{offline:true},data:[]}),{headers:{'Content-Type':'application/json'}}):caches.match('./offline.html')))))});
