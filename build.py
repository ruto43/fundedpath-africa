import json,html,os,shutil,re
from urllib.parse import quote as urlquote
from datetime import date as _date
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
SITE='https://ruto43.github.io/fundedpath-africa/'
SOC=[('Website',SITE,'🌐'),('WhatsApp Channel','https://whatsapp.com/channel/0029VbEZO9Z11ulYZZAyGN1D','💬'),('X','https://x.com/ruto46998','𝕏'),('Facebook','https://facebook.com/FundedPathAfrica','f'),('LinkedIn','https://www.linkedin.com/company/fundedpath-africa','in')]
REGISTER='https://docs.google.com/forms/d/e/1FAIpQLSe2kDVhAHNZ9DRwZ6Dp1hJWdTsHsvl2cl4GjxKOYP7AnirkYg/viewform'
NAV=[('Home','index.html'),('Opportunities','opportunities.html'),('Kenya','kenya.html'),('Closing Soon','closing-soon.html'),('Templates','templates.html'),('Register',REGISTER),('About','about.html')]
def e(x): return html.escape(str(x or ''),quote=True)
def social(cls='social'):
 return '<div class="'+cls+'"><span>Visit us:</span>'+''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}"><b>{i}</b> {n}</a>' for n,u,i in SOC)+'</div>'
def page(title,desc,body,path='',active='',canonical=''):
 pre='../' if path else ''
 nav=''.join(f'<a class="{"on" if n==active else ""}" href="{u if u.startswith("http") else pre+u}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else ""}>{n}</a>' for n,u in NAV)
 return f'''<!doctype html><html lang="en"><head><!-- Google tag (gtag.js) --><script async src="https://www.googletagmanager.com/gtag/js?id=G-G61LW30KW5"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-G61LW30KW5');</script><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} | FundedPath Africa</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)} | FundedPath Africa"><meta property="og:description" content="{e(desc)}"><link rel="canonical" href="{SITE}{e(canonical)}"><meta property="og:url" content="{SITE}{e(canonical)}"><meta property="og:image" content="{SITE}logo.webp"><meta property="og:type" content="website">
<link rel="icon" href="{pre}logo.webp"><link rel="manifest" href="{pre}manifest.webmanifest"><meta name="theme-color" content="#0B1F4A"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="apple-mobile-web-app-title" content="FundedPath"><link rel="apple-touch-icon" href="{pre}icons/icon-192.png"><link rel="stylesheet" href="{pre}style.css"><script>document.documentElement.dataset.theme=localStorage.theme||(matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light')</script></head>
<body><header><a class="brand" href="{pre}index.html"><img src="{pre}logo.webp" alt="FundedPath Africa logo"><span>FundedPath <em>Africa</em></span></a>
<button id="theme" aria-label="Toggle dark or light mode" aria-pressed="false">◐</button><nav aria-label="Main">{nav}</nav></header>
<main>{body}</main>
<footer><strong>FundedPath Africa</strong><p>Funded scholarships, fellowships &amp; internships for African students. Official links only — we never charge application fees.</p>{social()}<p><a href="{REGISTER}" target="_blank" rel="noopener">Register for alerts</a> · <a href="{pre}about.html">How we verify</a> · <a href="{pre}contact.html">Submit an opportunity</a> · <a href="{pre}privacy.html">Privacy</a></p><p><a href="https://ruto43.github.io/fundedpath-africa/">ruto43.github.io/fundedpath-africa</a></p><p>© 2027 FundedPath Africa</p></footer>
<a class="waFloat" href="https://whatsapp.com/channel/0029VbEZO9Z11ulYZZAyGN1D" target="_blank" rel="noopener" aria-label="Join WhatsApp Channel">💬 Join WhatsApp</a><button id="installBtn" class="installBtn" aria-label="Install FundedPath app" hidden>⬇ Install app</button><script src="{pre}app.js"></script></body></html>'''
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
def trunc(t,n=180):
 t=str(t or '')
 return t if len(t)<=n else t[:n].rsplit(' ',1)[0].rstrip(' ,;:')+'…'
def human_dl(r):
 if not r.get('deadline'): return None
 d=(_date.fromisoformat(r['deadline'])-_date.today()).days
 nice=_date.fromisoformat(r['deadline']).strftime('%-d %b %Y')
 label='Closes today' if d==0 else 'Closes tomorrow' if d==1 else f'Closes in {d} days' if d>0 else 'Closed'
 badge='<span class="badgeUrgent">Closing soon</span> ' if 0<=d<=7 else ''
 return f'{badge}<span class="deadline" data-deadline="{e(r["deadline"])}">⏳ {label} · {nice}</span>'
def pills(r):
 out=[];f=(r.get('funding','')+' '+r.get('description','')).lower()
 if 'unpaid' in f: out.append('<span class="pill warn">Unpaid</span>')
 elif 'not stated' in f or 'stipend tba' in f: out.append('<span class="pill warn">Stipend not stated</span>')
 if r.get('eligibility_scope')=='unknown_check_official': out.append('<span class="pill">Check eligibility</span>')
 out.append(f'<span class="pill ok">Last verified {e(r["last_verified"])}</span>' if r.get('last_verified') else '<span class="pill">Verification pending</span>')
 return ' '.join(out)
def card(r,pre='',compact=False):
 dl=human_dl(r) or (f'<span>🗓 {e(r["window"])} <small>(typical window, unconfirmed)</small></span>' if r.get('window') else '<span>🗓 Check official site for dates</span>')
 return f'''<article class="card{urgency(r)}" data-region="{e(r['region'])}" data-search="{e((r['name']+' '+r['type']+' '+r['country']+' '+r['host_country']+' '+r['levels']+' '+r['funding']).lower())}" data-type="{e(r['type'])}" data-eligible="{e(' '.join(r['eligible_country_codes']))}" data-scope="{e(r['eligibility_scope'])}" data-deadline="{e(r.get('deadline',''))}" data-funding="{e(r['funding'].lower())}" data-levels="{e(r['levels'].lower())}" data-kenya="{"1" if r.get('kenya') or r.get('country')=='Kenya' else ""}">
<span class="tag">{e(r['type'])}</span> <span class="tag flag" title="Offering / host country">{flaghtml(r,pre)} {e(r['host_country'])}</span>
<h3><a href="{pre}opportunity/{e(r['id'])}.html">{e(r['name'])}</a></h3>
{'' if compact else f"<p>{e(trunc(r['description']))}</p><p class='pills'>{pills(r)}</p>"}<p class="meta">{flaghtml(r,pre)} {e(r['host_country'])} · 🎓 {e(r['levels'])}<br>💰 {e(trunc(r['funding'],90) if compact else r['funding'])}<br>{dl}</p>
<div class="actions"><a class="btn" href="{pre}opportunity/{e(r['id'])}.html">View details</a><button class="save" data-id="{e(r['id'])}" aria-pressed="false" aria-label="Save {e(r['name'])}">☆ Save</button></div></article>'''
def listing(title,desc,items,active,intro,api_filter='all'):
 body=f'''<section class="hero small"><h1>{e(title)}</h1><p>{e(intro)}</p><p><strong>{len(items)}</strong> opportunities</p></section>
<section class="tools"><input id="q" type="search" placeholder="Search name, country, level, funding…" aria-label="Search opportunities">
<select id="type" aria-label="Filter by type"><option value="">All types</option>{''.join(f'<option>{t}</option>' for t in sorted({r['type'] for r in items}))}</select>
<label class="fromWrap">I'm from <select id="from" aria-label="Filter by your country"><option value="">Any country</option><option value="KE">Kenya</option><option value="UG">Uganda</option><option value="TZ">Tanzania</option><option value="RW">Rwanda</option><option value="ET">Ethiopia</option><option value="NG">Nigeria</option><option value="GH">Ghana</option><option value="ZA">South Africa</option><option value="EG">Egypt</option><option value="OTHER_AF">Another African country</option></select></label><label><input type="checkbox" id="savedOnly"> Saved only</label><span id="count" role="status"></span><span id="apiStatus" class="meta" role="status"></span><div class="chips" role="group" aria-label="Quick filters">{''.join(f'<button type="button" class="chip" data-chip="{k}" aria-pressed="false">{label}</button>' for k,label in [('fully','Fully Funded'),('masters',"Master's"),('undergrad','Undergraduate'),('kenya','Kenya'),('closing7','Closing in 7 days')])}</div><p class="meta">Listings marked “Check eligibility” are shown for every country — confirm eligibility on the official site.</p></section>
<section class="grid" id="grid" data-api-filter="{api_filter}">{''.join(card(r) for r in items)}</section><p id="empty" hidden>No matches. Try another search.</p><p class="loadWrap"><button id="loadMore" class="btn" hidden>Load more</button></p>'''
 return page(title,desc,body,active=active)
os.makedirs(f'{SRC}/opportunity',exist_ok=True)
kenya=[r for r in rows if r.get('kenya') or r.get('country')=='Kenya']
closing=sorted([r for r in rows if r.get('deadline')],key=lambda r:r['deadline'])
sch=[r for r in rows if r['type']=='Scholarship']; fel=[r for r in rows if r['type']=='Fellowship']; intern=[r for r in rows if 'Internship' in r['type']]
cats=[('Opportunities','opportunities.html',rows,'🎓'),('Kenya','kenya.html',kenya,'KE'),('Closing Soon','closing-soon.html',closing,'⏰'),('Scholarships','scholarships.html',sch,'🏆'),('Fellowships','fellowships.html',fel,'🤝'),('Internships','internships.html',intern,'💼')]
region_counts={name:sum(1 for r in rows if r['region']==name) for name in list(REGIONS)+['Global / beyond Africa']}
home_chips=''.join(f'<a class="chip" href="opportunities.html?chip={k}">{label}</a>' for k,label in [('fully','Fully Funded'),('masters',"Master's"),('undergrad','Undergraduate'),('kenya','Kenya'),('closing7','Closing in 7 days')])
ke_flag='<img class="flagIcon" src="flags/ke.svg" alt="Kenya flag" width="24" height="16">'
cat_html=''.join(f'<a href="{u}"><span>{ke_flag if i=="KE" else i}</span><strong>{n}</strong><small>{len(x)}</small></a>' for n,u,x,i in cats)
home=f'''<section class="hero compactHero"><h1>Funded opportunities for African students</h1>
<p>{len(rows)} scholarships, fellowships &amp; internships · official links · free</p>
<form action="opportunities.html"><input name="q" type="search" placeholder="Search scholarships, countries, fields…" aria-label="Search opportunities"><button class="btn">Search</button></form>
<div class="chips homeChips" aria-label="Quick filters">{home_chips}</div><p><a class="btn" href="{REGISTER}" target="_blank" rel="noopener">📝 Register for opportunity alerts →</a></p></section>
<section><h2>Browse</h2><div class="cats compact">{cat_html}</div></section>
<section><div class="sectionHead"><h2>⏰ Closing soon</h2><a href="closing-soon.html">See all {len(closing)} →</a></div><div class="grid" id="grid" data-api-filter="closing" data-limit="6">{''.join(card(r,compact=True) for r in closing[:6])}</div><p id="empty" hidden>No closing-soon opportunities yet — <a href="opportunities.html">browse all</a>.</p></section>
<section class="accelTeaser"><div><h2>📄 Free application templates</h2><p>CV, SOP, motivation letter and tracker in Word — download and fill in.</p></div><a class="btn" href="templates.html">Get templates →</a></section>
<section class="notice slim"><p>🛡️ We never charge to apply. <a href="about.html">How we verify →</a></p></section>'''
files={'index.html':page('Home','Funded scholarships, fellowships and internships for African students, with official links and deadlines.',home,active='Home'),
'opportunities.html':listing('All Opportunities',f'Search {len(rows)} scholarships, fellowships and internships for African students.',rows,'Opportunities','Search and filter every opportunity. Official application links only.','all'),
'kenya.html':listing('Kenya Opportunities','Kenya scholarships, attachments and internships with official links.',kenya,'Kenya','Opportunities in Kenya or open to Kenyans.','kenya'),
'closing-soon.html':listing('Closing Soon','Opportunities with confirmed closing deadlines, soonest first.',closing,'Closing Soon','Only confirmed deadlines are shown here — no guessed dates.','closing'),
'scholarships.html':listing('Scholarships','Funded scholarships for African students.',sch,'Scholarships','Undergraduate, Master’s and PhD scholarships.','Scholarship'),
'fellowships.html':listing('Fellowships','Fellowships for African students and early-career researchers.',fel,'Fellowships','Research, leadership and professional fellowships.','Fellowship'),
'internships.html':listing('Internships','Internships and research internships for African students.',intern,'Internships','Internships, attachments and research placements.','Internship'),

'templates.html':page('Free Templates & Resources','Free downloadable CV, statement of purpose, motivation letter, supervisor email, referee request and opportunity tracker templates for scholarship applicants.',f'''<section class="hero small"><h1>📄 Free templates &amp; resources</h1><p>Download the Word document, fill in your own details, and tailor every document to the programme. Always follow the provider's own instructions and word limit first.</p><p><a class="btn" href="{REGISTER}" target="_blank" rel="noopener">📝 Register for opportunity alerts →</a></p></section>
<section><div class="packs">{''.join(f'<article class="pack"><p class="kicker">{i} {k}</p><h3>{t}</h3><p>{d}</p><a class="btn" href="templates/{fn}" download>⬇ Download Word</a>{' <a class="btn alt" href="templates/opportunity-tracker.csv" download>⬇ CSV</a>' if fn=='opportunity-tracker.docx' else ''}</article>' for i,k,t,d,fn in [
('📄','CV','Academic CV template','Education, research, experience, leadership, skills and referees — newest first, no unexplained gaps.','cv-template.docx'),
('✍️','SOP','Statement of purpose template','Your question, preparation, evidence, why this programme, and where you are headed.','sop-template.docx'),
('💌','Motivation','Motivation letter template','Why this course, what you bring, why this institution — with your future plans.','motivation-letter-template.docx'),
('🧑‍🏫','Email','Supervisor outreach email','A short, respectful first email to a potential supervisor, with your CV attached.','supervisor-email-template.docx'),
('🤝','Referees','Referee request template','Ask early, with the deadline, programme link and your achievements in one message.','referee-request-template.docx'),
('🗓️','Tracker','Opportunity tracker (Word + CSV)','Track deadlines, documents, referees and status for every application — Word table or spreadsheet CSV.','opportunity-tracker.docx'),
('✅','Checklist','Document checklist','Passport, transcripts, English test, CV, letters — tick them off before you submit.','document-checklist.docx')])}</div></section>
<section class="prose"><h2>How to use them</h2><ol><li><strong>Read the official instructions first</strong> — word limits and required questions differ for every programme.</li><li><strong>Replace every [bracket]</strong> with your own facts and evidence. Delete guidance notes before submitting.</li><li><strong>Tailor each time:</strong> name the programme, its courses/labs and why they fit your goals. Never send one generic letter everywhere.</li><li><strong>Write in your own words</strong> and proofread carefully. Ask a lecturer or friend to read the final draft.</li></ol>
<h2>Trusted sources these templates are based on</h2><ul>
<li><a href="https://eures.europa.eu/looking-work-europass-helps-you-polish-your-cv-and-improve-your-skills-2024-03-01_en" target="_blank" rel="noopener">Europass / EURES (European Union)</a> — free official CV builder, newest experience first, clear simple language.</li>
<li><a href="https://gradschool.cornell.edu/inclusion/recruitment/prospective-students/writing-your-statement-of-purpose" target="_blank" rel="noopener">Cornell University Graduate School</a> — statement of purpose: interests, preparation, informed programme fit.</li>
<li><a href="https://education.ec.europa.eu/news/essential-tips-for-writing-a-great-motivation-letter" target="_blank" rel="noopener">European Commission — Study in Europe</a> — motivation letter: why this course, your strengths, why this institution.</li>
<li><a href="https://www2.daad.de/deutschland/stipendium/datenbank/en/21148-scholarship-database?detail=50076777" target="_blank" rel="noopener">DAAD scholarship database</a> — Europass CV in reverse chronological order, motivation letter with academic/professional/personal reasons.</li></ul>
<p class="meta">Templates are original FundedPath Africa wording informed by the guides above — no text copied. Browsing and applying on official provider sites is always free; never pay an application or “activation” fee.</p></section>''',active='Templates'),
'about.html':page('About / How We Verify','How FundedPath Africa verifies scholarships, fellowships and internships.',f'''<section class="hero small"><h1>About FundedPath Africa</h1><p>Helping African students find funded scholarships, fellowships and internships.</p></section><section class="prose"><h2>How we verify</h2><ul><li><strong>Official links:</strong> listings link to the provider, university, government or embassy page where we have identified it; report any link that lands elsewhere.</li><li><strong>Verification status:</strong> only listings with a last-verified date have been rechecked on that date; others are awaiting re-verification, so confirm details with the provider.</li><li><strong>Honest dates:</strong> exact deadlines only where the provider publishes them; typical windows are labelled unconfirmed.</li><li><strong>Last verified:</strong> dated listings show when we last checked the official page.</li><li><strong>No fees, ever:</strong> we never charge to apply and never host application forms.</li></ul><h2>Stay safe</h2><p>If anyone asks for an application, processing or “activation” fee, or payment via personal M-Pesa, it is not us and likely not the provider — stop and report it.</p></section>''',active='About'),
'contact.html':page('Contact / Submit Opportunity','Contact FundedPath Africa or submit an opportunity.',f'''<section class="hero small"><h1>Contact / Submit an opportunity</h1><p>Found a scholarship, fellowship or internship we should list? Send the official link — we verify before publishing.</p></section><section class="prose"><p>Fastest: message us via our <a href="https://whatsapp.com/channel/0029VbEZO9Z11ulYZZAyGN1D">WhatsApp Channel</a>, <a href="https://facebook.com/FundedPathAfrica">Facebook</a>, <a href="https://x.com/ruto46998">X</a> or <a href="https://www.linkedin.com/company/fundedpath-africa">LinkedIn</a>.</p><p>Report a broken link from any opportunity page, or open an issue on <a href="https://github.com/ruto43/fundedpath-africa/issues">GitHub</a>.</p></section>''',active='Contact'),
'offline.html':page('Offline','You are offline.',f'''<section class="hero"><h1>You are offline</h1><p>Reconnect to browse the latest opportunities.</p><p><a class="btn" href="index.html">Home</a></p></section>'''),
'privacy.html':page('Privacy','FundedPath Africa privacy policy.',f'''<section class="hero small"><h1>Privacy</h1></section><section class="prose"><p>We use <strong>Google Analytics</strong> (measurement ID G-G61LW30KW5) to count visits and see which pages are useful. Google Analytics may set cookies and collect device, browser, approximate location and pages visited. You can block cookies in your browser or use Google's Analytics opt-out add-on; the site works without them.</p><p>If you register through our Google Form, the details you submit are stored in Google Forms/Sheets and used only to send opportunity alerts you asked for. FundedPath Africa does not require an account to browse. Saved favourites and your dark/light choice are stored only in your browser (localStorage) and are not sent to us.</p><p>We link to official provider sites; their privacy policies apply once you leave this site. Never send us your passport, ID, bank or M-Pesa details — we will never ask for them.</p></section>''')}
for n,c in files.items(): open(f'{SRC}/{n}','w').write(c.replace('href="'+SITE+'"','href="'+SITE+('' if n=='index.html' else n)+'"').replace('content="'+SITE+'"','content="'+SITE+('' if n=='index.html' else n)+'"'))
for r in rows:
 share='https://wa.me/?text='+urlquote(f"{r['name']} — {r['funding']}. Apply: {r['url'] or 'https://ruto43.github.io/fundedpath-africa/opportunity/'+r['id']+'.html'}")
 dl=f"⏳ <strong>Deadline:</strong> {human_dl(r)} (confirmed)" if r.get('deadline') else (f"🗓 <strong>Typical window:</strong> {e(r['window'])} <em>(unconfirmed — check official site)</em>" if r.get('window') else "🗓 <strong>Dates:</strong> check official site")
 body=f'''<article class="detail"><span class="tag">{e(r['type'])}</span> <span class="tag flag" title="Offering / host country">{flaghtml(r,'../')} {e(r['host_country'])}</span>
<h1>{e(r['name'])}</h1><p class="lead">{e(r['description'])}</p>
<ul class="facts"><li>{flaghtml(r,'../')} <strong>Offering / host country:</strong> {e(r['host_country'])} ({e(', '.join(r['host_country_codes']) or 'multiple/see official')})</li><li>🌍 <strong>Eligibility:</strong> {e(r['eligibility_scope'].replace('_',' '))} — confirm on official site</li><li>🎓 <strong>Level / eligibility:</strong> {e(r['levels'])}</li>
<li>💰 <strong>Funding:</strong> {e(r['funding'])}</li><li>{dl}</li>
{f"<li>✅ <strong>Last verified:</strong> {e(r['last_verified'])}</li>" if r.get('last_verified') else ''}<li>🔎 <strong>Source:</strong> {e(r['source'])}</li></ul>
<div class="actions big">{f'<a class="btn" href="{e(r["url"])}" target="_blank" rel="noopener">Apply on official site →</a>' if r.get('url') else '<span class="btn disabled">Official link being verified</span>'}
<button class="save" data-id="{e(r['id'])}" aria-pressed="false" aria-label="Save {e(r['name'])}">☆ Save</button><a class="btn alt" aria-label="Share on WhatsApp" href="{share}" target="_blank" rel="noopener">Share on WhatsApp</a></div>
<p><a href="{e(r['report_url'])}" target="_blank" rel="noopener">Report broken link</a> · <a href="../opportunities.html">← All opportunities</a></p>
</article>'''
 open(f"{SRC}/opportunity/{r['id']}.html",'w').write(page(r['name'],f"{r['name']}: {r['funding']}. {r['description'][:140]}",body,path='opportunity/',canonical=f"opportunity/{r['id']}.html"))
open(f'{SRC}/style.css','w').write(''':root{--bg:#FAF7F0;--card:#fff;--surface:#fff;--text:#1A1F2B;--muted:#4B5563;--indigo:#0B1F4A;--terra:#8A5A00;--ochre:#8A5A00;--gold:#F2B134;--line:#E3DCCB}
[data-theme=dark]{--bg:#07122B;--card:#0E2148;--surface:#0E2148;--text:#F5F8FF;--muted:#B9C6DE;--indigo:#F2B134;--terra:#F2B134;--line:#29406E}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:var(--bg);color:var(--text);line-height:1.55}
a{color:inherit}h1,h2{letter-spacing:-.02em}header{position:sticky;top:0;z-index:5;background:#0B1F4A;color:#fff;padding:.6rem max(1rem,calc((100vw - 1150px)/2));display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center}
.brand{display:flex;gap:.6rem;align-items:center;text-decoration:none;font-weight:800;font-size:1.15rem}.brand img{width:42px;height:42px;border-radius:50%}.brand em{color:var(--gold);font-style:normal}
nav{display:flex;flex-wrap:wrap;gap:.2rem}nav a{color:#fff;text-decoration:none;padding:.35rem .55rem;border-radius:999px;font-size:.92rem}nav a:hover,nav a.on{background:var(--gold);color:#0B1F4A}
#theme{margin-left:auto;background:none;border:1px solid #fff6;color:#fff;border-radius:999px;width:38px;height:38px;cursor:pointer}
.social{display:flex;flex-wrap:wrap;gap:.4rem;align-items:center;justify-content:flex-start;font-size:.88rem}.social a{display:inline-flex;align-items:center;gap:.3rem;line-height:1.2;border:1px solid #8A5A00;border-radius:999px;padding:.25rem .6rem;text-decoration:none}header .social{width:100%}header .social a{color:#fff;border-color:#ffffff55}
.flagIcon{width:24px;height:16px;object-fit:cover;border-radius:3px;vertical-align:-3px;border:1px solid #0003}.flagIcon.big{width:36px;height:24px}.tag.flag{display:inline-flex;align-items:center;gap:.35rem;vertical-align:middle}
main{max-width:1150px;margin:auto;padding:1rem}
.hero{text-align:center;padding:2.6rem 1rem;background:linear-gradient(135deg,#0B1F4A,#14306B);color:#fff;border-radius:24px;margin-bottom:1.4rem}.hero p{color:#E6EDF9}.hero.small{padding:1.2rem 1rem}.hero h1{font-size:clamp(1.7rem,5vw,2.8rem);line-height:1.12}
.hero form{display:flex;gap:.5rem;max-width:560px;margin:1rem 0;align-items:stretch}.hero.small form,.hero form{margin-inline:auto}.hero form input{flex:1 1 auto;min-width:0;border:2px solid var(--gold);border-radius:14px}.hero form .btn{flex:0 0 auto;display:inline-flex;align-items:center}
.heroSocial{justify-content:center;margin-top:1rem}.heroSocial a{color:#fff;border-color:#ffffff66}
input,select{padding:.7rem;border:1px solid var(--line);border-radius:10px;background:var(--surface);color:var(--text);font:inherit}
.btn{background:var(--gold);color:#0B1F4A!important;border:0;padding:.65rem 1rem;border-radius:999px;font-weight:700;text-decoration:none;cursor:pointer;display:inline-block}.btn.alt{background:#0B1F4A;color:#fff!important;border:1px solid var(--gold)}.btn.disabled{opacity:.5}
.cats{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.8rem}.cats a{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:1rem;text-decoration:none;display:grid;gap:.2rem}.cats a:hover{border-color:var(--gold);box-shadow:0 6px 20px #0B1F4A22}.cats span{font-size:1.6rem}.cats small{color:var(--muted)}
.card[hidden]{display:none!important}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:1rem}
.card{background:var(--card);border:1.5px solid var(--line);border-left:6px solid var(--indigo);border-radius:16px;padding:1rem}.card.urgent{border-left-color:#B3261E}.card.soon{border-left-color:var(--ochre)}
.card h3{margin:.5rem 0}.card h3 a{text-decoration:none}.meta{color:var(--muted);font-size:.92rem}.deadline{font-weight:700;color:#B3261E}[data-theme=dark] .deadline{color:#FFB4A6}
.tag{background:#0B1F4A;color:#fff;border-radius:999px;padding:.15rem .55rem;font-size:.78rem;font-weight:700}.tag.flag{background:var(--surface);color:var(--text);border:1px solid var(--line)}
.tools{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin:1rem 0}.tools input[type=search]{flex:1 1 220px;min-width:0}.fromWrap{display:inline-flex;align-items:center;gap:.4rem}
.actions{display:flex;gap:.5rem;flex-wrap:wrap;margin-top:.8rem}.save{background:none;border:1.5px solid #8A5A00;color:var(--text);border-radius:999px;padding:.6rem .9rem;cursor:pointer;font:inherit}.save.saved{background:var(--gold);color:#0B1F4A}
.notice,.prose,.detail{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:1.2rem;margin:1.2rem 0}.detail h1{line-height:1.2}.lead{font-size:1.08rem}.facts{list-style:none;padding:0;display:grid;gap:.5rem}
footer{background:#0B1F4A;color:#fff;padding:1.5rem 1rem;margin-top:2rem}footer a{color:#fff}footer .social a{border-color:#ffffff44}
.waFloat{position:fixed;right:1rem;bottom:1rem;z-index:20;background:#25d366;color:#063!important;font-weight:800;text-decoration:none;padding:.75rem 1rem;border-radius:999px;box-shadow:0 4px 16px #0004}
.installBtn{position:fixed;left:1rem;bottom:1rem;z-index:20;background:#F2B134;color:#0B1F4A;border:0;font-weight:800;padding:.75rem 1rem;border-radius:999px;box-shadow:0 4px 16px #0004;cursor:pointer;font:inherit}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}header{box-shadow:0 2px 14px #0B1F4A33}.hero{box-shadow:0 10px 30px #0B1F4A26;padding:3rem 1.2rem}.hero h1{max-width:820px;margin:.2rem auto}.hero p{max-width:680px;margin-inline:auto}.card,.cats a{transition:transform .15s,box-shadow .15s,border-color .15s}.card:hover{transform:translateY(-2px);box-shadow:0 8px 24px #0B1F4A1c;border-color:#F2B134}.tools{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:.8rem}section>h2{margin:1.6rem 0 .8rem}@media(max-width:640px){main{padding:.7rem}.hero{padding:2rem .9rem;border-radius:18px}.hero form{flex-direction:column}.hero form .btn{justify-content:center}nav{order:3;width:100%}#theme{margin-left:auto}.grid{grid-template-columns:1fr}.waFloat{right:.7rem;bottom:.7rem}}
html,body{overflow-x:hidden}.grid{grid-template-columns:repeat(auto-fill,minmax(min(270px,100%),1fr))}.card,.cats a{min-width:0;overflow-wrap:anywhere}.tag{overflow-wrap:anywhere}.chips{display:flex;flex-wrap:wrap;gap:.45rem;width:100%}.chip{border:1.5px solid #8A5A00;background:var(--surface);color:var(--text);border-radius:999px;padding:.45rem .8rem;cursor:pointer;font:inherit;font-weight:600}.chip[aria-pressed=true]{background:#F2B134;color:#0B1F4A}.pills{display:flex;flex-wrap:wrap;gap:.35rem}.pill{border:1px solid var(--line);border-radius:999px;padding:.1rem .5rem;font-size:.78rem;color:var(--muted)}.pill.warn{border-color:#B3261E;color:#B3261E;font-weight:700}.pill.ok{color:#14632D;border-color:#14632D}.badgeUrgent{background:#B3261E;color:#fff;border-radius:999px;padding:.12rem .55rem;font-size:.78rem;font-weight:800}.loadWrap{text-align:center;margin:1.2rem 0}:focus-visible{outline-color:#8A5A00}

.kicker{color:#8A5A00;font-weight:800;letter-spacing:.04em;text-transform:uppercase;font-size:.82rem;margin:.2rem 0}.hero .kicker{color:var(--gold)}.meta.light{color:#E6EDF9}.actions.center{justify-content:center}.accel{display:grid;grid-template-columns:1.6fr 1fr;gap:1.2rem;background:linear-gradient(135deg,#0B1F4A,#14306B);color:#fff;border-radius:24px;padding:1.6rem;margin:1.4rem 0;box-shadow:0 10px 30px #0B1F4A26}.accel .kicker{color:var(--gold)}.accel p{color:#E6EDF9}.ticks{display:flex;flex-wrap:wrap;gap:.4rem 1.1rem;list-style:none;padding:0;font-weight:600}.ticks li::before{content:'✓ ';color:var(--gold);font-weight:800}.accelCard{background:#ffffff14;border:1px solid #ffffff33;border-radius:16px;padding:1rem;display:grid;gap:.25rem;align-content:start}.accelCard strong{color:var(--gold)}.accelCard span{color:#E6EDF9;font-size:.92rem}.accelCard small{color:#B9C6DE;margin-top:.4rem}.catCard{background:var(--card);border:1.5px solid var(--line);border-radius:16px;padding:1rem;display:grid;gap:.2rem}.catCard span{font-size:1.6rem}.catCard small{color:var(--muted)}.packs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(260px,100%),1fr));gap:1rem}.pack{background:var(--card);border:1.5px solid var(--line);border-radius:18px;padding:1.2rem;display:grid;align-content:start;gap:.4rem}.pack.featured{border-color:var(--gold);box-shadow:0 8px 24px #0B1F4A1c}.pack ul{padding-left:1.1rem;margin:.2rem 0}.plan li{margin:.45rem 0}@media(max-width:760px){.accel{grid-template-columns:1fr}}
@media(max-width:640px){header{padding:.5rem .7rem}nav{flex-wrap:nowrap;overflow-x:auto;max-width:100%}nav a{white-space:nowrap}.tools>*{max-width:100%}}
.hero.compactHero{padding:1.7rem 1rem 1.4rem;margin-bottom:1rem}.hero.compactHero h1{font-size:clamp(1.55rem,4.5vw,2.3rem)}.hero.compactHero p{margin:.35rem auto}.homeChips{justify-content:center;width:auto;margin-top:.7rem}.homeChips .chip{text-decoration:none;background:#ffffff14;color:#fff;border-color:#ffffff66}.homeChips .chip:hover{background:var(--gold);color:#0B1F4A}
.cats.compact{grid-template-columns:repeat(auto-fit,minmax(min(150px,100%),1fr));gap:.55rem}.cats.compact a{padding:.65rem .8rem;display:flex;align-items:center;gap:.5rem;border-radius:999px}.cats.compact span{font-size:1.05rem;line-height:1}.cats.compact strong{font-size:.92rem}.cats.compact small{margin-left:auto;font-weight:700}
.sectionHead{display:flex;align-items:baseline;justify-content:space-between;gap:1rem}.sectionHead a{font-weight:700}
.accelTeaser{display:flex;align-items:center;justify-content:space-between;gap:1rem;background:linear-gradient(135deg,#0B1F4A,#14306B);color:#fff;border-radius:18px;padding:1rem 1.2rem;margin:1.4rem 0}.accelTeaser h2{margin:0;font-size:1.15rem}.accelTeaser p{margin:.2rem 0 0;color:#E6EDF9}.accelTeaser .btn{flex:0 0 auto}
.notice.slim{padding:.8rem 1.1rem}.notice.slim p{margin:0}
@media(max-width:640px){.hero.compactHero{padding:1.3rem .8rem 1.1rem}.accelTeaser{flex-direction:column;align-items:flex-start}}
/* Browse pills: label + count always on one line, never wrap */
.cats.compact{grid-template-columns:repeat(auto-fit,minmax(min(210px,100%),1fr))}
.cats.compact a{flex-wrap:nowrap;overflow-wrap:normal;word-break:normal;padding:.65rem .85rem;gap:.45rem}
.cats.compact span{flex:0 0 auto;display:inline-flex;align-items:center}
.cats.compact strong{flex:1 1 auto;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;overflow-wrap:normal}
.cats.compact small{flex:0 0 auto;white-space:nowrap;font-variant-numeric:tabular-nums;overflow-wrap:normal}
@media(max-width:640px){.cats.compact{grid-template-columns:1fr 1fr;gap:.5rem}.cats.compact a{padding:.6rem .7rem;gap:.4rem}.cats.compact strong{font-size:.88rem}}
@media(max-width:380px){.cats.compact a{padding:.55rem .6rem;gap:.35rem}.cats.compact strong{font-size:.8rem}.cats.compact small{font-size:.78rem}.cats.compact span{font-size:.95rem}}
/* Floating Install/WhatsApp: compact, safe-area aware, end-of-page space reserved so they never cover footer/content */
html{scroll-padding-bottom:5.5rem}
footer{padding-bottom:calc(5.5rem + env(safe-area-inset-bottom,0px))}
.waFloat,.installBtn{bottom:calc(1rem + env(safe-area-inset-bottom,0px));max-width:calc(50vw - 1.25rem);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;line-height:1.2}
@media(max-width:640px){.waFloat{right:.7rem}.installBtn{left:.7rem}.waFloat,.installBtn{bottom:calc(.7rem + env(safe-area-inset-bottom,0px));padding:.65rem .85rem;font-size:.92rem;max-width:calc(50vw - 1rem)}}
''')
open(f'{SRC}/app.js','w').write('''
const themeBtn=document.getElementById('theme');themeBtn.setAttribute('aria-pressed',document.documentElement.dataset.theme==='dark');themeBtn.onclick=()=>{const t=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=t;localStorage.theme=t;themeBtn.setAttribute('aria-pressed',t==='dark')};
const saved=new Set(JSON.parse(localStorage.saved||'[]'));
function paint(){document.querySelectorAll('.save').forEach(b=>{const on=saved.has(b.dataset.id);b.textContent=on?'★ Saved':'☆ Save';b.classList.toggle('saved',on);b.setAttribute('aria-pressed',on)})}
document.addEventListener('click',e=>{if(e.target.classList.contains('save')){const id=e.target.dataset.id;saved.has(id)?saved.delete(id):saved.add(id);localStorage.saved=JSON.stringify([...saved]);paint();filter()}});
const q=document.getElementById('q'),type=document.getElementById('type'),so=document.getElementById('savedOnly'),fromEl=document.getElementById('from');
const params=new URLSearchParams(location.search);if(q&&params.get('q'))q.value=params.get('q');if(fromEl)fromEl.value=params.get('from')||localStorage.fromCountry||'';if(type&&params.get('type'))type.value=params.get('type');function syncURL(){const u=new URL(location.href);[['q',q?.value],['type',type?.value],['from',fromEl?.value]].forEach(([k,v])=>v?u.searchParams.set(k,v):u.searchParams.delete(k));history.replaceState(null,'',u);if(fromEl)localStorage.fromCountry=fromEl.value}
let activeChip=params.get('chip')||'',pageLimit=parseInt(document.getElementById('grid')?.dataset.limit||'20',10)||20;document.querySelectorAll('.chip[data-chip]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.chip===activeChip));document.querySelectorAll('.chip').forEach(ch=>ch.onclick=()=>{activeChip=activeChip===ch.dataset.chip?'':ch.dataset.chip;document.querySelectorAll('.chip').forEach(x=>x.setAttribute('aria-pressed',x.dataset.chip===activeChip));pageLimit=20;filter()});const loadBtn=document.getElementById('loadMore');if(loadBtn)loadBtn.onclick=()=>{pageLimit+=20;filter()};function chipOK(c){if(!activeChip)return true;const f=c.dataset.funding||'',l=c.dataset.levels||'';if(activeChip==='fully')return /fully funded|full tuition|full scholarship/.test(f);if(activeChip==='masters')return /master|msc|mphil|mba/.test(l);if(activeChip==='undergrad')return /undergrad|bachelor/.test(l);if(activeChip==='kenya')return c.dataset.kenya==='1'||(c.dataset.eligible||'').split(' ').includes('KE');if(activeChip==='closing7'){if(!c.dataset.deadline)return false;const d=Math.ceil((new Date(c.dataset.deadline+'T23:59:59')-new Date())/864e5);return d>=0&&d<=7}return true}function fromOK(c){const f=fromEl?.value;if(!f)return true;const scope=c.dataset.scope,elig=(c.dataset.eligible||'').split(' ');if(scope==='unknown_check_official')return true;if(f==='KE')return elig.includes('KE')||scope==='africa'||scope==='global';return scope==='africa'||scope==='global'}function filter(){syncURL();if(!document.querySelector('.card'))return;let n=0;const today=new Date().toISOString().slice(0,10);document.querySelectorAll('.card').forEach(c=>{const expired=c.dataset.deadline&&c.dataset.deadline<today;const ok=!expired&&(!q||!q.value||(c.dataset.search||'').includes(q.value.toLowerCase()))&&(!type||!type.value||c.dataset.type===type.value)&&(!so||!so.checked||saved.has(c.querySelector('.save')?.dataset.id))&&fromOK(c)&&chipOK(c);c.hidden=!ok||n>=pageLimit;if(ok)n++});
const cnt=document.getElementById('count'),emp=document.getElementById('empty');if(cnt)cnt.textContent=Math.min(n,pageLimit)+' of '+n+' shown';if(emp)emp.hidden=n>0;const lb=document.getElementById('loadMore');if(lb)lb.hidden=n<=pageLimit}
[q,type,so,fromEl].forEach(el=>el&&el.addEventListener('input',()=>{pageLimit=20;filter()}));
function deadlines(){document.querySelectorAll('.deadline[data-deadline]').forEach(el=>{if(el.dataset.done||!el.dataset.deadline)return;const t=new Date(el.dataset.deadline+'T23:59:59');if(isNaN(t))return;el.dataset.done=1;const d=Math.ceil((t-new Date())/864e5);el.textContent+=d<0?' — closed':d===0?' — closes today':d===1?' — 1 day left':` — ${d} days left`})}
paint();filter();deadlines();
/* --- Opportunities API: fetch api/opportunities.json, cache, fallback data.json, then static HTML --- */
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function cardHTML(r,compact){const ke=r.kenya||r.country==='Kenya';
const dl=r.deadline?`<span class="deadline" data-deadline="${esc(r.deadline)}">⏳ Closes ${esc(r.deadline)}</span>`:r.window?`<span>🗓 ${esc(r.window)} <small>(typical window, unconfirmed)</small></span>`:'<span>🗓 Check official site for dates</span>';
const flags=((r.host_flag_svgs&&r.host_flag_svgs.length)?r.host_flag_svgs:['flags/xx.svg']).slice(0,4).map(s=>`<img class="flagIcon" src="${esc(s)}" alt="" width="24" height="16" loading="lazy">`).join('');
const urg=r.deadline?(()=>{const d=Math.ceil((new Date(r.deadline+'T23:59:59')-new Date())/864e5);return isNaN(d)?'':d<=14?' urgent':d<=30?' soon':''})():'';
const descPills=compact?'':`<p>${esc((r.description||'').length>180?(r.description||'').slice(0,180).replace(/\s+\S*$/,'')+'…':(r.description||''))}</p><p class="pills">${/unpaid/i.test(r.funding+' '+r.description)?'<span class="pill warn">Unpaid</span>':/not stated/i.test(r.funding+' '+r.description)?'<span class="pill warn">Stipend not stated</span>':''}${r.eligibility_scope==='unknown_check_official'?'<span class="pill">Check eligibility</span>':''}${r.last_verified?`<span class="pill ok">Last verified ${esc(r.last_verified)}</span>`:'<span class="pill">Verification pending</span>'}</p>`;
return `<article class="card${urg}" data-region="${esc(r.region||'Global / beyond Africa')}" data-search="${esc((r.name+' '+r.type+' '+r.country+' '+(r.host_country||'')+' '+r.levels+' '+r.funding).toLowerCase())}" data-type="${esc(r.type)}" data-eligible="${esc((r.eligible_country_codes||[]).join(' '))}" data-scope="${esc(r.eligibility_scope||'unknown_check_official')}" data-deadline="${esc(r.deadline||'')}" data-funding="${esc((r.funding||'').toLowerCase())}" data-levels="${esc((r.levels||'').toLowerCase())}" data-kenya="${ke?'1':''}"><span class="tag">${esc(r.type)}</span> <span class="tag flag" title="Offering / host country">${flags} ${esc(r.host_country||r.country||'Multiple / see official site')}</span><h3><a href="opportunity/${esc(r.id)}.html">${esc(r.name)}</a></h3>${descPills}<p class="meta">${flags} ${esc(r.host_country||r.country||'Multiple / see official site')} · 🎓 ${esc(r.levels)}<br>💰 ${esc(r.funding)}<br>${dl}</p><div class="actions"><a class="btn" href="opportunity/${esc(r.id)}.html">View details</a><button class="save" data-id="${esc(r.id)}" aria-pressed="false" aria-label="Save ${esc(r.name)}">☆ Save</button></div></article>`}
function applyFilter(rows,f){if(f==='kenya')return rows.filter(r=>r.kenya||r.country==='Kenya');
if(f==='closing')return rows.filter(r=>r.deadline).sort((a,b)=>a.deadline.localeCompare(b.deadline));
if(f==='Internship')return rows.filter(r=>r.type.includes('Internship'));
if(f&&f!=='all')return rows.filter(r=>r.type===f);return rows}
function renderAPI(rows,src,updated){const g=document.getElementById('grid');if(!g||!Array.isArray(rows)||!rows.length)return false;
const lim=parseInt(g.dataset.limit||'0',10);let items=applyFilter(rows,g.dataset.apiFilter);if(lim)items=items.slice(0,lim);
g.innerHTML=items.map(r=>cardHTML(r,!!lim)).join('');
const st=document.getElementById('apiStatus');if(st)st.textContent=`· List updated ${updated||''} (${src})`;
paint();filter();deadlines();return true}
async function loadAPI(){const g=document.getElementById('grid');if(!g)return;
const KEY='fundedpath_api_v4';
try{const c=JSON.parse(localStorage.getItem(KEY)||'null');
if(c&&c.rows)renderAPI(c.rows,'cached',c.updated)}catch(e){}
for(const url of ['api/v1/opportunities.json','api/opportunities.json','data.json']){
try{const res=await fetch(url,{headers:{Accept:'application/json'}});if(!res.ok)continue;
const j=await res.json();const rows=Array.isArray(j)?j:j.data;const updated=j.meta?.updated_at?.slice(0,10)||'';
if(renderAPI(rows,'live API',updated)){try{localStorage.setItem(KEY,JSON.stringify({rows,updated,at:Date.now()}))}catch(e){}return}}catch(e){}}
const st=document.getElementById('apiStatus');if(st&&!st.textContent)st.textContent='· Showing saved list (offline)'}
loadAPI();
if('serviceWorker' in navigator){addEventListener('load',()=>{navigator.serviceWorker.register((location.pathname.includes('/opportunity/')?'../':'')+'sw.js').then(r=>r.update()).catch(()=>{});let swReloaded=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(swReloaded)return;swReloaded=true;location.reload()})})}
let deferredInstall;addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferredInstall=e;const b=document.getElementById('installBtn');if(b)b.hidden=false});
const ib=document.getElementById('installBtn');if(ib)ib.onclick=async()=>{if(!deferredInstall)return;deferredInstall.prompt();await deferredInstall.userChoice;deferredInstall=null;ib.hidden=true};
''')

# --- Downloadable templates (original wording, based on Europass/Cornell/EC/DAAD guidance) ---
os.makedirs(f'{SRC}/templates',exist_ok=True)
TEMPLATES={
'cv-template.md':"""# [YOUR FULL NAME]
[City, Country] · [phone with country code] · [professional email] · [LinkedIn/portfolio if relevant]

## Profile (2-3 lines)
[Your field and level, e.g. final-year BSc Biochemistry student] with experience in [strongest skill/area]. Interested in [research/professional goal]. [One measurable achievement.]

## Education (newest first)
**[Degree, e.g. BSc Biochemistry with IT]** — [University, City, Country] · [Month Year] - [Month Year / present]
- [Grade/class if strong] · Relevant courses: [3-5 courses]
- Final-year project: [title] — [one line: question, method, result]

**[Secondary school / diploma]** — [School, Country] · [Years] — [grade]

## Research & practical experience (newest first, no unexplained gaps)
**[Role]** — [Organisation, City] · [Month Year] - [Month Year]
- [Verb + what you did + result/number, e.g. Extracted DNA from 60 samples for ...]
- [Technique/tool you can defend in an interview]

## Leadership & service
- **[Role, Club/Organisation, Year]** — [what you organised/led, size of team or audience]

## Skills
- Laboratory/technical: [techniques]
- Computing: [Python/Excel/SPSS... with honest level]
- Languages: [Language — level, e.g. English C1 / IELTS 7.0, year]

## Awards & memberships
- [Award/fellowship, year] · [Professional society, year]

## Referees
[Name, Title, Department, University, email] · [Name, Title, Department, University, email]
(Available on request is acceptable where the form allows it.)

---
Tips: keep to 2 pages unless asked otherwise; newest first; every bullet starts with a verb and shows evidence; tailor to each application; proofread. For European applications you can also build the official format free with Europass.
""",
'sop-template.md':"""# Statement of Purpose — [Programme name, University]
[Your full name] · [proposed degree, e.g. MSc ...] · [intake year]

## 1. Opening: your question (1 paragraph)
[Start with the specific problem or question that drives you, and the moment/experience that made it real. State the programme and degree you are applying for.]

## 2. Preparation (1-2 paragraphs)
[Your degree, key courses, final-year project: question, your role, method, what you learned. Add lab/work experience and skills that prove readiness — evidence, not adjectives.]

## 3. What you want to study (1 paragraph)
[The area/questions you will focus on, in enough detail to show you understand the field and current directions.]

## 4. Why this programme (1 paragraph — rewrite for every application)
[Name specific courses, labs, faculty or facilities and how they fit your plan. Why here, not anywhere else?]

## 5. Future goals & close (1 paragraph)
[Short-term and long-term goals, how this degree is the bridge, and the contribution you hope to make. End with confidence.]

---
Tips: follow the programme word/page limit and prompt exactly (typically 500-1,000 words or 1-2 pages); academic focus; active voice; your own words; proofread; ask two people to read it. Guidance: Cornell Graduate School statement-of-purpose guide.
""",
'motivation-letter-template.md':"""# Motivation Letter — [Programme name]
[Your name] · [email] · [date]
To the Selection Committee, [Programme / University]

Dear Committee,

[Opening: one memorable, personal sentence about the problem you want to solve, then why you are applying to this course now.]

[Why this course: what you hope to learn, the track/specialisation you choose and why, and how it connects to your background.]

[What you bring: two or three experiences — project, work, volunteering — with evidence of skills and qualities that will benefit the cohort. Do not be shy about strengths; back them with facts.]

[Why this institution/programme: name specific courses, universities, mobility path, labs or partners, and why a joint/international programme suits your goals.]

[Future plans: concrete next step after graduating and the impact you aim for at home/in your field.]

Thank you for considering my application. I would be honoured to join [programme] and contribute [specific contribution].

Yours faithfully,
[Full name]

---
Tips: answer why this course, what you bring, why this institution; tailor every letter; respect the word limit (often 500-1,000 words, sometimes one page); proofread. Guidance: European Commission motivation-letter tips; DAAD letter-of-motivation requirements.
""",
'supervisor-email-template.md':"""Subject: Prospective [MSc/PhD] student interested in [their research area] — [Your Name]

Dear Professor [Surname],

My name is [name], a [final-year BSc / MSc graduate] in [field] at [university, country]. I am applying for [programme/intake] and hope to work on [topic].

I read your work on [specific paper/project] and was especially interested in [one specific point]. In my own [final-year project/role], I [method + result in one line], which connects to your group through [shared question/technique].

Would you be open to supervising a student on [proposed direction], or advise me on applying to your group? I have attached my CV [and transcript] for your convenience.

Thank you for your time.
Kind regards,
[Full name] · [university] · [email] · [LinkedIn if relevant]

---
Tips: one professor, one specific paper, one clear ask; keep under 200 words; attach CV as PDF named YourName-CV.pdf; send Tuesday-Thursday morning their time; follow up once after 10-14 days.
""",
'referee-request-template.md':"""Subject: Request for recommendation letter — [Programme], deadline [date]

Dear Dr [Surname],

I hope you are well. I am applying for [programme, university/country], closing [deadline, timezone]. You supervised/taught me in [course/project, year], so I would be grateful if you could write a recommendation letter for me.

To make it easy, attached are: my CV, the programme link [official URL], and three points you may wish to mention: [achievement 1], [achievement 2], [achievement 3]. The letter should be submitted by [how: portal link/email] by [date — give at least 2-3 weeks].

Please let me know if you are able to write a strong letter, or if you need anything else from me. Thank you very much for your support.

Kind regards,
[Full name] · [programme/department] · [phone]

---
Tips: ask early; always attach CV + official link + deadline; remind politely one week before; thank them afterwards and share the outcome.
""",
'document-checklist.md':"""# Scholarship Document Checklist — [Programme name]
Deadline: [date, time, timezone] · Official link: [URL]

- [ ] Passport (valid at least 6 months beyond start date) / national ID
- [ ] Degree certificate or completion letter (certified translation if needed)
- [ ] Full transcripts + grading scale explanation
- [ ] Academic CV (2 pages, newest first)
- [ ] Statement of purpose / motivation letter (within word limit, tailored)
- [ ] Recommendation letters: [referee 1 asked date] · [referee 2 asked date]
- [ ] English test certificate (IELTS/TOEFL/Duolingo as required) or medium-of-instruction letter
- [ ] Research proposal (if required)
- [ ] Supervisor acceptance email (if required)
- [ ] Application form completed + fee paid only if official (keep receipt)
- [ ] Copies saved: one folder per programme, files named YourName-Document.pdf
- [ ] Submitted on official site on [date]; confirmation email saved

Rule: apply at least 3 days before the deadline. Never pay unofficial agents or activation fees.
""",
'opportunity-tracker.csv':"Opportunity,Host country,Level,Funding,Deadline (date),Deadline timezone,Official link,Documents needed,Referee 1,Referee 2,English test,Status,Notes\nExample Scholarship,United Kingdom,Master's,Fully funded,2027-01-15,23:59 GMT,https://official.example,CV; SOP; transcripts,Dr A - asked 1 Dec,Dr B - confirmed,IELTS booked,Preparing,Replace this row with your first application\n",
}
# --- Word (.docx) versions: dependency-free OOXML writer (navy/gold FundedPath styling) ---
import zipfile as _zip
from xml.sax.saxutils import escape as _xesc
NAVY='0B1F4A';GOLD='F2B134';CREAM='FAF3E3';GREY='4B5563';LIGHT='F2F5FB'
def _runs(text,size=22,color='1A1F2B',bold=False,italic=False):
 out=[]
 for i,part in enumerate(text.split('**')):
  if not part: continue
  b=bold or i%2==1
  out.append(f'<w:r><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="{size}"/><w:color w:val="{color}"/>{"<w:b/>" if b else ""}{"<w:i/>" if italic else ""}</w:rPr><w:t xml:space="preserve">{_xesc(part)}</w:t></w:r>')
 return ''.join(out)
def _para(text='',size=22,color='1A1F2B',bold=False,italic=False,align=None,before=0,after=120,style=None,shading=None,border=None,indent=None,hanging=None,line=300):
 pr=f'<w:pPr>{f"<w:pStyle w:val=\"{style}\"/>" if style else ""}<w:spacing w:before="{before}" w:after="{after}" w:line="{line}" w:lineRule="auto"/>'
 if align: pr+=f'<w:jc w:val="{align}"/>'
 if shading: pr+=f'<w:shd w:val="clear" w:fill="{shading}"/>'
 if border: pr+='<w:pBdr>'+''.join(f'<w:{side} w:val="single" w:sz="{sz}" w:space="{sp}" w:color="{col}"/>' for side,sz,sp,col in border)+'</w:pBdr>'
 if indent is not None: pr+=f'<w:ind w:left="{indent}"'+(f' w:hanging="{hanging}"' if hanging else '')+'/>'
 return '<w:p>'+pr+'</w:pPr>'+_runs(text,size,color,bold,italic)+'</w:p>'
def _cell(text,width,size=19,bold=False,color='1A1F2B',shading=None,align=None):
 tc=f'<w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/><w:vAlign w:val="center"/>'
 if shading: tc+=f'<w:shd w:val="clear" w:fill="{shading}"/>'
 tc+='<w:tcMar><w:top w:w="60" w:type="dxa"/><w:bottom w:w="60" w:type="dxa"/><w:left w:w="90" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tcMar></w:tcPr>'
 return tc+_para(text,size=size,color=color,bold=bold,align=align,after=40,line=260)+'</w:tc>'
def _table(headers,rows,widths,size=19):
 borders='<w:tblBorders>'+''.join(f'<w:{s} w:val="single" w:sz="6" w:space="0" w:color="D8DEEA"/>' for s in ('top','left','bottom','right','insideH','insideV'))+'</w:tblBorders>'
 t=f'<w:tbl><w:tblPr><w:tblW w:w="{sum(widths)}" w:type="dxa"/><w:tblLayout w:type="fixed"/>{borders}</w:tblPr><w:tblGrid>'+''.join(f'<w:gridCol w:w="{w}"/>' for w in widths)+'</w:tblGrid>'
 t+='<w:tr><w:trPr><w:tblHeader/></w:trPr>'+''.join(_cell(h,w,size=size,bold=True,color='FFFFFF',shading=NAVY) for h,w in zip(headers,widths))+'</w:tr>'
 for i,row in enumerate(rows):
  t+='<w:tr>'+''.join(_cell(c,w,size=size,shading=LIGHT if i%2 else None) for c,w in zip(row,widths))+'</w:tr>'
 return t+'</w:tbl>'
def _docx(path,title,body,landscape=False):
 styles='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/><w:sz w:val="22"/><w:color w:val="1A1F2B"/></w:rPr></w:rPrDefault><w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="300" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults><w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/></w:style><w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:pPr><w:spacing w:after="80"/></w:pPr><w:rPr><w:b/><w:sz w:val="40"/><w:color w:val="0B1F4A"/></w:rPr></w:style><w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:pPr><w:keepNext/><w:spacing w:before="300" w:after="100"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:sz w:val="27"/><w:color w:val="0B1F4A"/></w:rPr></w:style></w:styles>'''
 footer='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'+_para('Template from FundedPath Africa · ruto43.github.io/fundedpath-africa — delete this footer before submitting.',size=16,color=GREY,align='center',after=0)+'</w:ftr>'
 pg='<w:pgSz w:w="16838" w:h="11906" w:orient="landscape"/>' if landscape else '<w:pgSz w:w="11906" w:h="16838"/>'
 sect=f'<w:sectPr><w:footerReference w:type="default" r:id="rId2"/>{pg}<w:pgMar w:top="1134" w:right="1134" w:bottom="1134" w:left="1134" w:header="567" w:footer="567"/></w:sectPr>'
 doc=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><w:body>{body}{sect}</w:body></w:document>'
 ct='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/><Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/><Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>'''
 rels='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>'''
 drels='''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/></Relationships>'''
 core=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:title>{_xesc(title)}</dc:title><dc:creator>FundedPath Africa</dc:creator></cp:coreProperties>'
 with _zip.ZipFile(path,'w',_zip.ZIP_DEFLATED) as z:
  for name,data in [('[Content_Types].xml',ct),('_rels/.rels',rels),('word/document.xml',doc),('word/styles.xml',styles),('word/footer1.xml',footer),('word/_rels/document.xml.rels',drels),('docProps/core.xml',core)]:
   info=_zip.ZipInfo(name,date_time=(2027,1,1,0,0,0));info.compress_type=_zip.ZIP_DEFLATED;z.writestr(info,data)
def _md_docx(path,md):
 lines=md.strip().split('\n');title=lines[0].lstrip('# ').strip();out=[];subtitle=True
 if 'Document Checklist' in title:
  out.append(_para(title,size=34,color=NAVY,bold=True,style='Title',border=[('bottom',18,6,GOLD)]))
  items=[]
  for ln in lines[1:]:
   ln=ln.strip()
   if ln.startswith('- [ ]'): items.append(ln[5:].strip())
   elif ln.startswith('Deadline:'): out.append(_para(ln,size=21,color=GREY,after=180))
   elif ln.startswith('Rule:'): pass
  out.append(_table(['✓','Document','Notes / date done'],[['☐',i,''] for i in items],[620,6500,2518],size=20))
  out.append(_para('Rule: apply at least 3 days before the deadline. Never pay unofficial agents or activation fees.',size=20,italic=True,before=220,shading=CREAM,border=[('left',18,10,GOLD)],indent=180))
  return _docx(path,title,''.join(out))
 for ln in lines:
  s=ln.strip()
  if not s: continue
  if s=='---': continue
  if s.startswith('# '): out.append(_para(s[2:],size=34,color=NAVY,bold=True,style='Title',align='center' if '[' in s else None,border=[('bottom',18,6,GOLD)],after=160))
  elif s.startswith('## '): out.append(_para(s[3:],size=27,color=NAVY,bold=True,style='Heading1',border=[('bottom',10,4,GOLD)]));subtitle=False
  elif s.startswith('- [ ]'): out.append(_para('☐  '+s[5:].strip(),indent=420,hanging=360,after=80))
  elif s.startswith('- '): out.append(_para('•  '+s[2:],indent=420,hanging=240,after=80))
  elif s.startswith('Subject:'): out.append(_para(s,bold=True,color=NAVY,shading=LIGHT,before=120,after=200,indent=160));subtitle=False
  elif s.startswith(('Tips:','Rule:')): out.append(_para(s,size=20,italic=True,before=240,shading=CREAM,border=[('left',18,10,GOLD)],indent=180))
  elif subtitle: out.append(_para(s,size=21,color=GREY,align='center',after=200));subtitle=False
  else: out.append(_para(s))
 _docx(path,title,''.join(out))
def _tracker_docx(path,csv_text):
 import csv as _csv,io as _io
 rows=list(_csv.reader(_io.StringIO(csv_text)));headers,example=rows[0],rows[1]
 widths=[1600,950,800,950,950,950,1450,1250,1000,1000,950,850,1300]
 body=_para('Opportunity Tracker',size=34,color=NAVY,bold=True,style='Title',border=[('bottom',18,6,GOLD)])
 body+=_para('One row per application. The first row is an example — replace it, then add your own. Sort by deadline and check weekly; apply at least 3 days before each deadline.',size=21,color=GREY,after=200)
 body+=_table(headers,[example]+[['']*len(headers) for _ in range(12)],widths,size=17)
 _docx(path,'Opportunity Tracker',body,landscape=True)
for _stale in __import__('glob').glob(f'{SRC}/templates/*.md'): os.remove(_stale)
for fn,content in TEMPLATES.items():
 if fn.endswith('.csv'):
  open(f'{SRC}/templates/{fn}','w').write(content)
  _tracker_docx(f"{SRC}/templates/{fn[:-4]}.docx",content)
 else:
  _md_docx(f"{SRC}/templates/{fn[:-3]}.docx",content)

urls=['','templates.html','opportunities.html','kenya.html','closing-soon.html','scholarships.html','fellowships.html','internships.html','about.html','contact.html','privacy.html']+[f"opportunity/{r['id']}.html" for r in rows]
open(f'{SRC}/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>https://ruto43.github.io/fundedpath-africa/{u}</loc></url>\n' for u in urls)+'</urlset>\n')
open(f'{SRC}/robots.txt','w').write('User-agent: *\nAllow: /\nSitemap: https://ruto43.github.io/fundedpath-africa/sitemap.xml\n')

# --- Opportunities API (static JSON endpoint; data.json kept for compatibility) ---
import datetime
os.makedirs(f'{SRC}/api',exist_ok=True)
meta={'name':'FundedPath Africa Opportunities API','version':'1.1','updated_at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),'count':len(rows),'kenya_count':len(kenya),'closing_soon_count':len(closing),'expired_count':len(expired),'total_including_expired':len(all_rows),'source':'Official provider pages only; deadlines exact only where provider publishes them, typical windows labelled unconfirmed.','endpoints':{'v1_all':'https://ruto43.github.io/fundedpath-africa/api/v1/opportunities.json','v1_kenya':'https://ruto43.github.io/fundedpath-africa/api/v1/kenya.json','v1_closing_soon':'https://ruto43.github.io/fundedpath-africa/api/v1/closing-soon.json','v1_scholarships':'https://ruto43.github.io/fundedpath-africa/api/v1/scholarships.json','v1_fellowships':'https://ruto43.github.io/fundedpath-africa/api/v1/fellowships.json','v1_internships':'https://ruto43.github.io/fundedpath-africa/api/v1/internships.json','v1_expired':'https://ruto43.github.io/fundedpath-africa/api/v1/expired.json','all':'https://ruto43.github.io/fundedpath-africa/api/opportunities.json','legacy':'https://ruto43.github.io/fundedpath-africa/data.json','meta':'https://ruto43.github.io/fundedpath-africa/api/meta.json'},'docs':'https://ruto43.github.io/fundedpath-africa/API.md'}
json.dump({'meta':meta,'data':rows},open(f'{SRC}/api/opportunities.json','w'),ensure_ascii=False,indent=1)
os.makedirs(f'{SRC}/api/v1',exist_ok=True)
for fn,items in [('opportunities',rows),('kenya',kenya),('closing-soon',closing),('scholarships',sch),('fellowships',fel),('internships',intern),('expired',expired)]:
 json.dump({'meta':{**meta,'count':len(items),'endpoint':f'https://ruto43.github.io/fundedpath-africa/api/v1/{fn}.json'},'data':items},open(f'{SRC}/api/v1/{fn}.json','w'),ensure_ascii=False,indent=1)
json.dump(meta,open(f'{SRC}/api/v1/meta.json','w'),ensure_ascii=False,indent=1)
json.dump(meta,open(f'{SRC}/api/meta.json','w'),ensure_ascii=False,indent=1)
open(f'{SRC}/_headers','w').write('/api/*\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=300, stale-while-revalidate=86400\n/data.json\n  Access-Control-Allow-Origin: *\n  Cache-Control: public, max-age=300, stale-while-revalidate=86400\n/flags/*\n  Cache-Control: public, max-age=604800, immutable\n/sw.js\n  Cache-Control: no-cache\n/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n')
open(f'{SRC}/_redirects','w').write('/api/opportunities /api/opportunities.json 200\n/api/meta /api/meta.json 200\n/api/v1/opportunities /api/v1/opportunities.json 200\n/api/v1/kenya /api/v1/kenya.json 200\n/api/v1/closing-soon /api/v1/closing-soon.json 200\n/api/v1/scholarships /api/v1/scholarships.json 200\n/api/v1/fellowships /api/v1/fellowships.json 200\n/api/v1/internships /api/v1/internships.json 200\n/api/v1/expired /api/v1/expired.json 200\n/api/v1/meta /api/v1/meta.json 200\n')

# Extensionless API copies (GitHub Pages ignores Netlify _redirects) + 404 + favicon
import shutil as _sh
for _src,_dst in [('api/opportunities.json','api/opportunities'),('api/meta.json','api/meta')]+[(f'api/v1/{n}.json',f'api/v1/{n}') for n in ['opportunities','kenya','closing-soon','scholarships','fellowships','internships','expired','meta']]:
 _sh.copyfile(f'{SRC}/{_src}',f'{SRC}/{_dst}')
open(f'{SRC}/404.html','w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page not found | FundedPath Africa</title><link rel="icon" href="/fundedpath-africa/logo.webp"><link rel="stylesheet" href="/fundedpath-africa/style.css"></head><body><main style="max-width:720px;margin:12vh auto;padding:24px;text-align:center"><img src="/fundedpath-africa/logo.webp" alt="FundedPath Africa" width="96" height="96"><h1>Page not found</h1><p>That file or page is not available. It may have moved.</p><p><a class="btn" href="/fundedpath-africa/">Home</a> <a class="btn" href="/fundedpath-africa/opportunities.html">Opportunities</a> <a class="btn" href="/fundedpath-africa/templates.html">Free templates</a></p></main></body></html>')
try:
 _png=open(f'{SRC}/icons/icon-192.png','rb').read()
 import struct as _st
 open(f'{SRC}/favicon.ico','wb').write(_st.pack('<HHH',0,1,1)+_st.pack('<BBBBHHII',0,0,0,0,1,32,len(_png),22)+_png)
except Exception as _e:
 print('favicon skipped',_e)
print('kenya',len(kenya),'closing',len(closing),'sch',len(sch),'fel',len(fel),'intern',len(intern),'detail',len(rows))
print('blank url',sum(not r.get('url') for r in rows))
