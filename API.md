# FundedPath Africa Opportunities API v1

Free, public, read-only JSON. No key, no fees. Official provider links;
exact deadlines only where the provider publishes them — typical windows are
labelled unconfirmed. Please link back to https://ruto43.github.io/fundedpath-africa

## Endpoints

| Endpoint | Returns |
|---|---|
| `GET https://ruto43.github.io/fundedpath-africa/api/v1/opportunities.json` | Active opportunities `{meta,data}` |
| `GET https://ruto43.github.io/fundedpath-africa/api/v1/kenya.json` | Kenya / open-to-Kenyans |
| `GET https://ruto43.github.io/fundedpath-africa/api/v1/closing-soon.json` | Confirmed deadlines, soonest first |
| `GET https://ruto43.github.io/fundedpath-africa/api/v1/scholarships.json` / `fellowships.json` / `internships.json` | By type |
| `GET https://ruto43.github.io/fundedpath-africa/api/v1/expired.json` | Past-deadline rows (excluded from active lists) |
| `GET https://ruto43.github.io/fundedpath-africa/api/v1/meta.json` | Counts + `updated_at` |
| `GET https://ruto43.github.io/fundedpath-africa/api/opportunities.json`, `https://ruto43.github.io/fundedpath-africa/data.json` | Legacy (still supported) |

Extensionless rewrites work too, e.g. `https://ruto43.github.io/fundedpath-africa/api/v1/opportunities`.
CORS open, cache 5 min + stale-while-revalidate 1 day.

## Opportunity fields (new in v1.1)
`host_country`, `host_country_codes` (ISO 3166-1 alpha-2; `EU` for EU-wide,
empty = multiple/see official), `host_flag_svgs` (self-hosted, e.g.
`flags/ke.svg`), `eligible_country_codes`, `eligibility_scope`
(`kenya_confirmed|africa|global|unknown_check_official`), `status`
(`active|expired`), plus id/name/type/country/levels/funding/description/
window/deadline/url/source/last_verified/report_url. Flag emojis removed.
Eligibility scope is conservative: unknown means confirm on official site.

## Updates
Verify on official provider pages only, merge with
`python3 update_list.py --add new-verified.json`, push GitHub main →
GitHub Pages deploys → API + pages update. Past deadlines auto-expire from
active lists at build time and in the browser.
