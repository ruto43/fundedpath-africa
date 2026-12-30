# FundedPath Africa — standalone site
275 opportunities, dark/light, search/filters, Kenya CEMA section, logo. No Muse banner.

## Deploy free (pick one)
### Netlify (easiest, 2 min)
1. netlify.com → sign up free → Add new site → Deploy manually
2. Drag this whole folder (or zip) into upload box
3. Site live at your-name.netlify.app → Site settings → Change site name to fundedpath-africa
### Vercel
vercel.com → Add New Project → upload/import folder → Deploy. No build command, output = root.
### GitHub Pages
Create repo fundedpath-africa → upload index.html, data.json, logo.webp → Settings → Pages → Deploy from branch main /root.

## Real-time updates?
Static site does NOT auto-update by itself. Muse daily job updates data.json here; re-upload folder / push to GitHub to publish new listings. GitHub Pages + daily push = closest to automatic. Netlify/Vercel connected to GitHub auto-deploy on every push — recommended setup.
## Edit listings
Edit data.json (name,type,country,levels,funding,description,window,deadline,url,kenya).
