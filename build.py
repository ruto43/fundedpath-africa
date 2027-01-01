import json,html,os,shutil,re
from datetime import date
SRC=os.path.dirname(os.path.abspath(__file__))
rows=json.load(open(f'{SRC}/data.json'))
from flags import enrich,write_flag_svgs
for r in rows: enrich(r)
TODAY=date.today().isoformat()
for r in rows: r['status']='expired' if r.get('deadline') and r['deadline']<TODAY else 'active'
all_rows=rows; expired=[r for r in rows if r['status']=='expired']; rows=[r for r in rows if r['status']=='active']
write_flag_svgs(f'{SRC}/flags',[c for r in all_rows for c in r['host_country_codes']])
assert len({r['id'] for r in rows})==len(rows)
SOC=[('WhatsApp Channel','https://whatsapp.com/channel/0029VbEZO9Z11ulYZZAyGN1D','💬'),('X','https://x.com/ruto46998','𝕏'),('Facebook','https://facebook.com/FundedPathAfrica','f'),('LinkedIn','https://www.linkedin.com/company/fundedpath-africa','in')]
NAV=[('Home','index.html'),('Opportunities','opportunities.html'),('Kenya','kenya.html'),('Closing Soon','closing-soon.html'),('Scholarships','scholarships.html'),('Fellowships','fellowships.html'),('Internships','internships.html'),('About','about.html'),('Contact','contact.html')]
def e(x): return html.escape(str(x or ''),quote=True)
def social(cls='social'):
 return '<div class="'+cls+'"><span>Visit us:</span>'+''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}"><b>{i}</b> {n}</a>' for n,u,i in SOC)+'</div>'
def page(title,desc,body,path='',active=''):
 pre='../' if path else ''
 nav=''.join(f'<a class="{"on" if n==active else ""}" href="{pre}{u}">{n}</a>' for n,u in NAV)
 return f'''<!doctype html><html lang="en"><head><!-- Google tag (gtag.js) --><script async src="https://www.googletagmanager.com/gtag/js?id=G-G61LW30KW5"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-G61LW30KW5');</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | FundedPath Africa</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)} | FundedPath Africa"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="https://fundedpath-africa.netlify.app/logo.webp"><meta property="og:type" content="website">
<link rel="icon" href="{pre}logo.webp"><link rel="manifest" href="{pre}manifest.webmanifest"><meta name="theme-color" content="#1E3A5F"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="FundedPath"><link rel="apple-touch-icon" href="{pre}icons/icon-192.png"><link rel="stylesheet" href="{pre}style.css"><script>document.documentElement.dataset.theme=localStorage.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')</script></head>
<body><header><a class="brand" href="{pre}index.html"><img src="{pre}logo.webp" alt="FundedPath Africa logo"><span>FundedPath <em>Africa</em></span></a>
<button id="theme" aria-label="Toggle dark light mode">◐</button><nav>{nav}</nav>{social()}</header>
<main>{body}</main>
<footer><strong>FundedPath Africa</strong><p>Funded scholarships, fellowships &amp; internships for African students. Official links only — we never charge application fees.</p>{social()}<p><a href="{pre}about.html">How we verify</a> · <a href="{pre}contact.html">Submit an opportunity</a> · <a href="{pre}privacy.html">Privacy</a></p><p>© 2027 FundedPath Africa</p></footer>
<a class="waFloat" href="https://whatsapp.com/channel/0029VbEZO9Z11ulYZZAyGN1D" target="_blank" rel="noopener" aria-label="Join WhatsApp Channel">💬 Join WhatsApp</a><button id="installBtn" class="installBtn" hidden>⬇ Install app</button><script src="{pre}app.js"></script></body></html>'''
def flaghtml(r,pre=''):
 return ''.join(f'<img class="flagIcon" src="{pre}{e(s)}" alt="{e(r["host_country"])} flag" width="24" height="16" loading="lazy">' for s in r['host_flag_svgs'][:4])
REGIONS={'East Africa':{'KE','UG','TZ','RW','ET','BI','SS','SO','DJ','ER'},'West Africa':{'NG','GH','CI','SN','ML','BF','NE','BJ','TG','SL','LR','GN','GM','MR','CV','GW'},'Southern Africa':{'ZA','ZM','ZW','BW','NA','MZ','AO','MW','LS','SZ','MG','MU','SC','KM'},'North Africa':{'EG','MA','DZ','TN','LY','SD'},'Central Africa':{'CM','CD','CG','GA','TD','CF','GQ','ST'}}
def region(r):
 codes=set(r['host_country_codes'])
 for name,cs in REGIONS.items():
  if codes & cs: return name
 return 'Global / beyond Africa'
for r in all_rows: r['region']=region(r)
def urgency(r):
 if not r.get('deadline'): return ''
 from datetime import date as _d
 d=(_d.fromisoformat(r['deadline'])-_d.today()).days
 return ' urgent' if d<=14 else ' soon' if d<=30 else ''
def card(r,pre=''):
 dl=f'<span class="deadline" data-deadline="{e(r["deadline"])}">⏳ Closes {e(r["deadline"])}</span>' if r.get('deadline') else (f'<span>🗓 {e(r["window"])} <small>(typical window, unconfirmed)</small></span>' if r.get('window') else '<span>🗓 Check official site for dates</span>')
 return f'''<article class="card{urgency(r)}" data-region="{e(r['region'])}" data-search="{e((r['name']+' '+r['type']+' '+r['country']+' '+r['host_country']+' '+r['levels']+' '+r['funding']).lower())}" data-type="{e(r['type'])}" data-eligible="{e(' '.join(r['eligible_country_codes']))}" data-scope="{e(r['eligibility_scope'])}" data-deadline="{e(r.get('deadline',''))}">
<span class="tag">{e(r['type'])}</span> <span class="tag flag" title="Offering / host country">{flaghtml(r,pre)} {e(r['host_country'])}</span>
<h3><a href="{pre}opportunity/{e(r['id'])}.html">{e(r['name'])}</a></h3>
<p>{e(r['description'][:180])}</p><p class="meta">{flaghtml(r,pre)} {e(r['host_country'])} · 🎓 {e(r['levels'])}<br>💰 {e(r['funding'])}<br>{dl}</p>
<div class="actions"><a class="btn" href="{pre}opportunity/{e(r['id'])}.html">View details</a><button class="save" data-id="{e(r['id'])}">☆ Save</button></div></article>'''
def listing(title,desc,items,active,intro,api_filter='all'):
 body=f'''<section class="hero small"><h1>{e(title)}</h1><p>{e(intro)}</p><p><strong>{len(items)}</strong> opportunities</p></section>
<section class="tools"><input id="q" type="search" placeholder="Search name, country, level, funding…" aria-label="Search opportunities">
<select id="type" aria-label="Filter by type"><option value="">All types</option>{''.join(f'<option>{t}</option>' for t in sorted({r['type'] for r in items}))}</select>
<label class="fromWrap">I'm from <select id="from" aria-label="Filter by your country"><option value="">Any country</option><option value="KE">Kenya</option><option value="UG">Uganda</option><option value="TZ">Tanzania</option><option value="RW">Rwanda</option><option value="ET">Ethiopia</option><option value="NG">Nigeria</option><option value="GH">Ghana</option><option value="ZA">South Africa</option><option value="EG">Egypt</option><option value="OTHER_AF">Another African country</option></select></label><label><input type="checkbox" id="savedOnly"> Saved only</label><span id="count"></span><span id="apiStatus" class="meta" role="status"></span></section>
<section class="grid" id="grid" data-api-filter="{api_filter}">{''.join(card(r) for r in items)}</section><p id="empty" hidden>No matches. Try another search.</p>'''
 return page(title,desc,body,active=active)
os.makedirs(f'{SRC}/opportunity',exist_ok=True)
kenya=[r for r in rows if r.get('kenya') or r.get('country')=='Kenya']
closing=sorted([r for r in rows if r.get('deadline')],key=lambda r:r['deadline'])
sch=[r for r in rows if r['type']=='Scholarship']; fel=[r for r in rows if r['type']=='Fellowship']; intern=[r for r in rows if 'Internship' in r['type']]
cats=[('Opportunities','opportunities.html',rows,'🎓'),('Kenya Opportunities','kenya.html',kenya,'KE'),('Closing Soon','closing-soon.html',closing,'⏰'),('Scholarships','scholarships.html',sch,'🏆'),('Fellowships','fellowships.html',fel,'🤝'),('Internships','internships.html',intern,'💼')]
region_counts={name:sum(1 for r in rows if r['region']==name) for name in list(REGIONS)+['Global / beyond Africa']}
home=f'''<section class="hero earth"><div class="heroText"><p class="kicker">FUNDEDPATH AFRICA</p><h1>Your future,<br>funded.</h1>
<p>Scholarships, fellowships &amp; internships for African students — {len(rows)} opportunities with official application links, honest deadlines and no fees ever.</p>
<form action="opportunities.html"><input name="q" type="search" placeholder="Search scholarships, countries, fields…" aria-label="Search opportunities"><button class="btn">Search</button></form>{social('social heroSocial')}</div><div class="heroArt" aria-hidden="true"><span class="sun"></span><span class="mountain"></span></div></section>
<section><h2>Spotlight by region</h2><div class="regions">{''.join(f'<button class="regionChip" data-region="{n}">{n}<small>{region_counts[n]}</small></button>' for n in region_counts)}</div><p class="meta" id="regionNote">Tap a region to filter closing-soon opportunities below. <a href="opportunities.html">Browse all {len(rows)} →</a></p></section>
<section><h2>Browse by category</h2><div class="cats">{''.join(f'<a href="{u}"><span>{'<img class="flagIcon big" src="flags/ke.svg" alt="Kenya flag" width="36" height="24">' if i=='KE' else i}</span><strong>{n}</strong><small>{len(x)} opportunities</small></a>' for n,u,x,i in cats)}</div></section>
<section><h2>⏰ Closing soon — confirmed deadlines</h2><div class="grid" id="grid" data-api-filter="closing">{''.join(card(r) for r in closing)}</div><p id="empty" hidden>No closing-soon opportunities in that region yet — <a href="opportunities.html">browse all</a>.</p></section>
<section class="notice"><h2>🛡️ Stay safe</h2><p>FundedPath Africa never charges to apply. If anyone asks for an application, processing or “activation” fee, or payment via personal M-Pesa, it is not us — stop and report it.</p><a href="about.html">How we verify →</a></section>'''
files={'index.html':page('Home','Funded scholarships, fellowships and internships for African students, with official links and deadlines.',home,active='Home'),
'opportunities.html':listing('All Opportunities',f'Search {len(rows)} scholarships, fellowships and internships for African students.',rows,'Opportunities','Search and filter every opportunity. Official application links only.','all'),
'kenya.html':listing('Kenya Opportunities','Kenya scholarships, attachments and internships with official links.',kenya,'Kenya','Opportunities in Kenya or open to Kenyans.','kenya'),
'closing-soon.html':listing('Closing Soon','Opportunities with confirmed closing deadlines, soonest first.',closing,'Closing Soon','Only confirmed deadlines are shown here — no guessed dates.','closing'),
'scholarships.html':listing('Scholarships','Funded scholarships for African students.',sch,'Scholarships','Undergraduate, Master’s and PhD scholarships.','Scholarship'),
'fellowships.html':listing('Fellowships','Fellowships for African students and early-career researchers.',fel,'Fellowships','Research, leadership and professional fellowships.','Fellowship'),
'internships.html':listing('Internships','Internships and research internships for African students.',intern,'Internships','Internships, attachments and research placements.','Internship'),
'about.html':page('About / How We Verify','How FundedPath Africa verifies scholarships, fellowships and internships.',f'''<section class="hero small"><h1>About FundedPath Africa</h1><p>Helping African students find funded scholarships, fellowships and internships.</p>{social()}</section><section class="prose"><h2>How we verify</h2><ul><li><strong>Official links:</strong> listings link to the provider, university, government or embassy page where we have identified it; report any link that lands elsewhere.</li><li><strong>Verification status:</strong> only listings with a last-verified date have been rechecked on that date; others are awaiting re-verification, so confirm details with the provider.</li><li><strong>Honest dates:</strong> exact deadlines only where the provider publishes them; typical windows are labelled unconfirmed.</li><li><strong>Last verified:</strong> dated listings show when we last checked the official page.</li><li><strong>No fees, ever:</strong> we never charge to apply and never host application forms.</li></ul><h2>Stay safe</h2><p>If anyone asks for an application, processing or “activation” fee, or payment via personal M-Pesa, it is not us and likely not the provider — stop and report it.</p></section>''',active='About'),
'contact.html':page('Contact / Submit Opportunity','Contact FundedPath Africa or submit an opportunity.',f'''<section class="hero small"><h1>Contact / Submit an opportunity</h1><p>Found a scholarship, fellowship or internship we should list? Send the official link — we verify before publishing.</p>{social()}</section><section class="prose"><p>Fastest: message us via our <a href="https://whatsapp.com/channel/0029VbEZO9Z11ulYZZAyGN1D">WhatsApp Channel</a>, <a href="https://facebook.com/FundedPathAfrica">Facebook</a>, <a href="https://x.com/ruto46998">X</a> or <a href="https://www.linkedin.com/company/fundedpath-africa">LinkedIn</a>.</p><p>Report a broken link from any opportunity page, or open an issue on <a href="https://github.com/ruto43/fundedpath-africa/issues">GitHub</a>.</p></section>''',active='Contact'),
'offline.html':page('Offline','You are offline.',f'''<section class="hero"><h1>You are offline</h1><p>Reconnect to browse the latest opportunities.</p><p><a class="btn" href="index.html">Home</a></p></section>'''),
'privacy.html':page('Privacy','FundedPath Africa privacy policy.',f'''<section class="hero small"><h1>Privacy</h1></section><section class="prose"><p>We use <strong>Google Analytics</strong> (measurement ID G-G61LW30KW5) to count visits and see which pages are useful. Google Analytics may set cookies and collect device, browser, approximate location and pages visited. You can block cookies in your browser or use Google's Analytics opt-out add-on; the site works without them.</p><p>FundedPath Africa does not require an account. Saved favourites and your dark/light choice are stored only in your browser (localStorage) and are not sent to us.</p><p>We link to official provider sites; their privacy policies apply once you leave this site. Never send us your passport, ID, bank or M-Pesa details — we will never ask for them.</p>{social()}</section>''')}
for n,c in files.items(): open(f'{SRC}/{n}','w').write(c)
for r in rows:
 share='https://wa.me/?text='+html.escape(f"{r['name']} — {r['funding']}. Apply: {r['url'] or 'https://fundedpath-africa.netlify.app/opportunity/'+r['id']+'.html'}",quote=True)
 dl=f"⏳ <strong>Deadline:</strong> {e(r['deadline'])} (confirmed)" if r.get('deadline') else (f"🗓 <strong>Typical window:</strong> {e(r['window'])} <em>(unconfirmed — check official site)</em>" if r.get('window') else "🗓 <strong>Dates:</strong> check official site")
 body=f'''<article class="detail"><span class="tag">{e(r['type'])}</span> <span class="tag flag" title="Offering / host country">{flaghtml(r,'../')} {e(r['host_country'])}</span>
<h1>{e(r['name'])}</h1><p class="lead">{e(r['description'])}</p>
<ul class="facts"><li>{flaghtml(r,'../')} <strong>Offering / host country:</strong> {e(r['host_country'])} ({e(', '.join(r['host_country_codes']) or 'multiple/see official')})</li><li>🌍 <strong>Eligibility:</strong> {e(r['eligibility_scope'].replace('_',' '))} — confirm on official site</li><li>🎓 <strong>Level / eligibility:</strong> {e(r['levels'])}</li>
<li>💰 <strong>Funding:</strong> {e(r['funding'])}</li><li>{dl}</li>
{f"<li>✅ <strong>Last verified:</strong> {e(r['last_verified'])}</li>" if r.get('last_verified') else ''}<li>🔎 <strong>Source:</strong> {e(r['source'])}</li></ul>
<div class="actions big">{f'<a class="btn" href="{e(r["url"])}" target="_blank" rel="noopener">Apply on official site →</a>' if r.get('url') else '<span class="btn disabled">Official link being verified</span>'}
<button class="save" data-id="{e(r['id'])}">☆ Save</button><a class="btn alt" href="{share}" target="_blank" rel="noopener">Share on WhatsApp</a></div>
<p><a href="{e(r['report_url'])}" target="_blank" rel="noopener">Report broken link</a> · <a href="../opportunities.html">← All opportunities</a></p>
<section class="notice"><h2>Visit us for daily deadlines</h2>{social()}</section></article>'''
 open(f"{SRC}/opportunity/{r['id']}.html",'w').write(page(r['name'],f"{r['name']}: {r['funding']}. {r['description'][:140]}",body,path='opportunity/'))
open(f'{SRC}/style.css','w').write(''':root{--bg:#FAF7F2;--card:#F0EAE1;--surface:#fff;--text:#261F1B;--muted:#6B5D52;--indigo:#1E3A5F;--terra:#9E472A;--ochre:#C98A1B;--gold:#FFC800;--line:#D8C9B8}
[data-theme=dark]{--bg:#1B1512;--card:#2A211C;--surface:#241C17;--text:#F5EDE3;--muted:#C4B2A2;--indigo:#8FB0D8;--terra:#E08A63;--line:#4A382C}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.55}
a{color:inherit}h1,h2{letter-spacing:-.02em}header{position:sticky;top:0;z-index:5;background:#1E3A5F;color:#fff;padding:.6rem max(1rem,calc((100vw - 1150px)/2));display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center}
.brand{display:flex;gap:.6rem;align-items:center;text-decoration:none;font-weight:800;font-size:1.15rem}.brand img{width:42px;height:42px;border-radius:50%}.brand em{color:var(--gold);font-style:normal}
nav{display:flex;flex-wrap:wrap;gap:.2rem}nav a{color:#fff;text-decoration:none;padding:.35rem .55rem;border-radius:999px;font-size:.92rem}nav a:hover,nav a.on{background:var(--terra);color:#fff}
#theme{margin-left:auto;background:none;border:1px solid #fff6;color:#fff;border-radius:999px;width:38px;height:38px;cursor:pointer}
.social{display:flex;flex-wrap:wrap;gap:.4rem;align-items:center;justify-content:flex-start;font-size:.88rem}.social a{display:inline-flex;align-items:center;gap:.3rem;line-height:1.2;border:1px solid var(--terra);border-radius:999px;padding:.25rem .6rem;text-decoration:none}header .social{width:100%}header .social a{color:#fff;border-color:#ffffff55}
.flagIcon{width:24px;height:16px;object-fit:cover;border-radius:3px;vertical-align:-3px;border:1px solid #0003}.flagIcon.big{width:36px;height:24px}.tag.flag{display:inline-flex;align-items:center;gap:.35rem;vertical-align:middle}
main{max-width:1150px;margin:auto;padding:1rem}
.hero{text-align:center;padding:2.2rem 1rem}.hero.small{padding:1.2rem 1rem}.hero h1{font-size:clamp(1.7rem,5vw,2.8rem);line-height:1.12}
.hero.earth{display:grid;grid-template-columns:1.6fr 1fr;text-align:left;background:#1E3A5F;color:#FAF7F2;border-radius:24px;padding:0;overflow:hidden;margin-bottom:1.4rem}
.heroText{padding:2.4rem 2rem}.heroText .kicker{color:var(--gold);font-weight:800;letter-spacing:.14em;margin:0}.hero.earth h1{font-size:clamp(2.4rem,6vw,4rem);margin:.4rem 0;color:#fff}
.heroArt{position:relative;background:var(--terra);min-height:280px}.sun{position:absolute;top:12%;left:50%;transform:translateX(-50%);width:150px;height:150px;border-radius:50%;background:var(--gold)}
.mountain{position:absolute;bottom:0;left:8%;width:0;height:0;border-left:150px solid transparent;border-right:150px solid transparent;border-bottom:170px solid #FAF7F2}
.hero form{display:flex;gap:.5rem;max-width:560px;margin:1rem 0;align-items:stretch}.hero.small form,.hero:not(.earth) form{margin-inline:auto}.hero form input{flex:1 1 auto;min-width:0;border:2px solid var(--terra);border-radius:14px}.hero form .btn{flex:0 0 auto;display:inline-flex;align-items:center}
.heroSocial{justify-content:flex-start;margin-top:1rem}.heroSocial a{color:#FAF7F2;border-color:#ffffff66}.hero.small .heroSocial{justify-content:center}
input,select{padding:.7rem;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--text);font:inherit}
.btn{background:var(--terra);color:#fff!important;border:0;padding:.65rem 1rem;border-radius:999px;font-weight:700;text-decoration:none;cursor:pointer;display:inline-block}.btn.alt{background:#1E3A5F;color:#fff!important}.btn.disabled{opacity:.5}
.regions{display:flex;flex-wrap:wrap;gap:.5rem}.regionChip{background:var(--card);color:var(--text);border:1.5px solid var(--line);border-radius:999px;padding:.55rem 1rem;font:inherit;font-weight:700;cursor:pointer;display:inline-flex;gap:.45rem;align-items:center}.regionChip small{background:var(--terra);color:#fff;border-radius:999px;padding:.05rem .45rem}.regionChip.on{background:#1E3A5F;color:#fff;border-color:#1E3A5F}
.cats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.8rem}.cats a{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:1rem;text-decoration:none;display:grid;gap:.2rem}.cats a:hover{border-color:var(--terra)}.cats span{font-size:1.6rem}.cats small{color:var(--muted)}
.card[hidden]{display:none!important}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:1rem}
.card{background:var(--card);border:1.5px solid var(--line);border-left:6px solid var(--indigo);border-radius:16px;padding:1rem}.card.urgent{border-left-color:var(--terra)}.card.soon{border-left-color:var(--ochre)}
.card h3{margin:.5rem 0}.card h3 a{text-decoration:none}.meta{color:var(--muted);font-size:.92rem}.deadline{font-weight:700;color:var(--terra)}
.tag{background:#1E3A5F;color:#fff;border-radius:999px;padding:.15rem .55rem;font-size:.78rem;font-weight:700}.tag.flag{background:var(--surface);color:var(--text);border:1px solid var(--line)}
.tools{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin:1rem 0}.tools input[type=search]{flex:1 1 220px;min-width:0}.fromWrap{display:inline-flex;align-items:center;gap:.4rem}
.actions{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:.8rem}.save{background:none;border:1.5px solid var(--terra);color:var(--text);border-radius:999px;padding:.6rem .9rem;cursor:pointer;font:inherit}.save.saved{background:var(--terra);color:#fff}
.notice,.prose,.detail{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:1.2rem;margin:1.2rem 0}.detail h1{line-height:1.2}.lead{font-size:1.08rem}.facts{list-style:none;padding:0;display:grid;gap:.5rem}
footer{background:#261F1B;color:#FAF7F2;padding:1.5rem 1rem;margin-top:2rem}footer a{color:#FAF7F2}footer .social a{border-color:#ffffff44}
.waFloat{position:fixed;right:1rem;bottom:1rem;z-index:20;background:#25d366;color:#063!important;font-weight:800;text-decoration:none;padding:.75rem 1rem;border-radius:999px;box-shadow:0 4px 16px #0004}
.installBtn{position:fixed;left:1rem;bottom:1rem;z-index:20;background:var(--gold);color:#261F1B;border:0;font-weight:800;padding:.75rem 1rem;border-radius:999px;box-shadow:0 4px 16px #0004;cursor:pointer;font:inherit}
@media(max-width:640px){nav{order:3;width:100%;overflow-x:auto;flex-wrap:nowrap}nav a{white-space:nowrap}.hero.earth{grid-template-columns:1fr}.heroArt{min-height:150px}.sun{width:90px;height:90px}.mountain{border-left-width:90px;border-right-width:90px;border-bottom-width:100px}.heroText{padding:1.6rem 1.2rem}.hero form{flex-direction:column}.hero form .btn{justify-content:center}.tools>*{flex:1 1 100%}}
''')
open(f'{SRC}/app.js','w').write('''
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
''')
urls=['','opportunities.html','kenya.html','closing-soon.html','scholarships.html','fellowships.html','internships.html','about.html','contact.html','privacy.html']+[f"opportunity/{r['id']}.html" for r in rows]
open(f'{SRC}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://fundedpath-africa.netlify.app/{u}</loc></url>\n' for u in urls)+'</urlset>\n')
open(f'{SRC}/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://fundedpath-africa.netlify.app/sitemap.xml\n')

# --- Opportunities API (static JSON endpoint; data.json kept for compatibility) ---
import datetime
os.makedirs(f'{SRC}/api',exist_ok=True)
meta={'name':'FundedPath Africa Opportunities API','version':'1.1','updated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),'count':len(rows),'kenya_count':len(kenya),'closing_soon_count':len(closing),'expired_count':len(expired),'total_including_expired':len(all_rows),'source':'Official provider pages only; deadlines exact only where provider publishes them, typical windows labelled unconfirmed.','endpoints':{'v1_all':'/api/v1/opportunities.json','v1_kenya':'/api/v1/kenya.json','v1_closing_soon':'/api/v1/closing-soon.json','v1_scholarships':'/api/v1/scholarships.json','v1_fellowships':'/api/v1/fellowships.json','v1_internships':'/api/v1/internships.json','v1_expired':'/api/v1/expired.json','all':'/api/opportunities.json','legacy':'/data.json','meta':'/api/meta.json'},'docs':'/API.md'}
json.dump({'meta':meta,'data':rows},open(f'{SRC}/api/opportunities.json','w'),ensure_ascii=False,indent=1)
os.makedirs(f'{SRC}/api/v1',exist_ok=True)
for fn,items in [('opportunities',rows),('kenya',kenya),('closing-soon',closing),('scholarships',sch),('fellowships',fel),('internships',intern),('expired',expired)]:
 json.dump({'meta':{**meta,'count':len(items),'endpoint':f'/api/v1/{fn}.json'},'data':items},open(f'{SRC}/api/v1/{fn}.json','w'),ensure_ascii=False,indent=1)
json.dump(meta,open(f'{SRC}/api/v1/meta.json','w'),ensure_ascii=False,indent=1)
json.dump(meta,open(f'{SRC}/api/meta.json','w'),ensure_ascii=False,indent=1)
open(f'{SRC}/_headers','w').write('/api/*\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=300, stale-while-revalidate=86400\n/data.json\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=300, stale-while-revalidate=86400\n/flags/*\n  Cache-Control: public, max-age=604800, immutable\n/sw.js\n  Cache-Control: no-cache\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
open(f'{SRC}/_redirects','w').write('/api/opportunities /api/opportunities.json 200\n/api/meta /api/meta.json 200\n/api/v1/opportunities /api/v1/opportunities.json 200\n/api/v1/kenya /api/v1/kenya.json 200\n/api/v1/closing-soon /api/v1/closing-soon.json 200\n/api/v1/scholarships /api/v1/scholarships.json 200\n/api/v1/fellowships /api/v1/fellowships.json 200\n/api/v1/internships /api/v1/internships.json 200\n/api/v1/expired /api/v1/expired.json 200\n/api/v1/meta /api/v1/meta.json 200\n')
print('kenya',len(kenya),'closing',len(closing),'sch',len(sch),'fel',len(fel),'intern',len(intern),'detail',len(rows))
print('blank url',sum(not r.get('url') for r in rows))
