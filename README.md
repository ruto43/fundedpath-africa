# FundedPath Africa — standalone site
285 opportunities, dark/light, search/filters, Kenya CEMA section, logo. No Muse banner.

## Channels
- Website: https://ruto43.github.io/fundedpath-africa
- X: https://x.com/ruto46998
- Facebook: https://www.facebook.com/FundedPathAfrica
- LinkedIn: https://www.linkedin.com/company/fundedpath-africa
- WhatsApp Channel (daily deadline alerts): https://whatsapp.com/channel/0029VbEZO9Z11ulYZZAyGN1D

## Deploy (GitHub Pages — current live host)
Repo ruto43/fundedpath-africa → Settings → Pages → Deploy from branch main /root. Live: https://ruto43.github.io/fundedpath-africa/ (Netlify unpublished 1 Jan 2027). Push to main to publish updates.

## Real-time updates?
Static site does NOT auto-update by itself. Muse daily job updates data.json here; re-upload folder / push to GitHub to publish new listings. GitHub Pages + daily push = closest to automatic. GitHub Pages rebuilds on every push to main.
## Edit listings
Edit data.json (name,type,country,levels,funding,description,window,deadline,url,kenya).

## Features (30 Dec 2026)
Closing-soon countdown strip, quick filter chips, last-verified dates, report-broken (GitHub issues), WhatsApp share, save favourites (localStorage), trust/no-fees scam warning, deadline-alert interest signup (placeholder, stored locally — connect Formspree/Buttondown to collect), analytics hooks (set window.ANALYTICS_ID for GA4; events: page_view, apply_click, whatsapp_share, favourite_toggle, chip_filter, report_broken, alert_signup), mobile sticky Apply bar on detail view.

## Multipage site (31 Dec 2026)
Static multipage build, no build step on GitHub Pages. Pages: index, opportunities, kenya, closing-soon, scholarships, fellowships, internships, about, contact, privacy + opportunity/<id>.html for all 284 listings, style.css, app.js, sitemap.xml, robots.txt. Social links (WhatsApp Channel, X, Facebook, LinkedIn) in header/footer/hero/detail. Dark/light remembered, search/filter, saved favourites.
Regenerate after editing data.json: `python3 build.py` (in this folder), then push all files to GitHub main; GitHub Pages rebuilds from main.

## Opportunities API (1 Jan 2027)
Public JSON API: `https://ruto43.github.io/fundedpath-africa/api/opportunities.json` ({meta,data}, 285), `https://ruto43.github.io/fundedpath-africa/api/meta.json`, legacy `https://ruto43.github.io/fundedpath-africa/data.json`. Docs: API.md. Site fetches API on load with browser/service-worker cache, falls back to data.json then static cards. Daily update: verify on official pages, `python3 update_list.py --add new-verified.json`, push GitHub main, GitHub Pages rebuilds. PWA installable (manifest + sw.js v2, WhatsApp float button).
