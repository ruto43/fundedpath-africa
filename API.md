# FundedPath Africa Opportunities API

Free, public, read-only JSON. No key, no fees. Official provider links only;
exact deadlines only where the provider publishes them — typical windows are
labelled unconfirmed. Please link back to https://fundedpath-africa.netlify.app

## Endpoints

| Endpoint | Returns |
|---|---|
| `GET /api/opportunities.json` | `{ "meta": {...}, "data": [ ...opportunities ] }` |
| `GET /api/opportunities` | Same (Netlify rewrite) |
| `GET /api/meta.json` | Count, Kenya count, closing-soon count, `updated_at` |
| `GET /data.json` | Legacy: bare array of opportunities |

CORS is open (`Access-Control-Allow-Origin: *`), cache 5 min +
stale-while-revalidate 1 day, so apps/bots can poll it safely.

## Example

```js
const { meta, data } = await (await fetch(
  'https://fundedpath-africa.netlify.app/api/opportunities.json')).json();
console.log(meta.count, meta.updated_at);
const kenya = data.filter(o => o.kenya);
const closing = data.filter(o => o.deadline)
  .sort((a, b) => a.deadline.localeCompare(b.deadline));
```

## Opportunity object

```json
{
  "id": "cema-internship-program-2027",
  "name": "CEMA Internship Program 2027",
  "type": "Internship",               // Scholarship | Fellowship | Internship | Research Internship | Grant
  "country": "Kenya",
  "kenya": true,                      // in Kenya or open to Kenyans
  "levels": "Recent graduates",
  "funding": "Paid / stipend as stated by provider",
  "description": "…",
  "window": "Open now — closes 8 Jan 2027",
  "deadline": "2027-01-08",           // "" if provider has not published an exact date
  "url": "https://official-provider-page",
  "source": "Provider advert, date",
  "last_verified": "2027-01-01",
  "report_url": "https://github.com/ruto43/fundedpath-africa/issues/new?..."
}
```

## How the list updates (daily)

1. New opportunities are verified on **official provider pages only**
   (aggregators/handbooks are leads, never verification). No invented
   deadlines, funding or eligibility.
2. Verified rows are merged with:
   `python3 update_list.py --add new-verified.json`
   (validates schema, dedupes by `id`/official URL, rebuilds API + pages).
3. Push to GitHub `main` → Netlify auto-deploys → `/api/opportunities.json`
   and every page update together.
4. The website itself fetches the API on load (cached in the browser +
   service worker), falls back to `/data.json`, then to the static HTML
   cards — so the list stays fresh even on a cached page, and still works
   offline.

Useful checks: `python3 update_list.py --check-links` (official-link health),
`--expire` (past-deadline review list), `--rebuild` (regenerate API/pages).
