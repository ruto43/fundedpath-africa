#!/usr/bin/env python3
"""FundedPath daily list updater — API edition.

The list updates through ONE source of truth: data.json.
build.py turns it into the public API (api/opportunities.json + api/meta.json)
and rebuilds every page. The website fetches the API at runtime, so after a
push, visitors get the new list without waiting for cached HTML.

Daily flow (no invented facts):
  1. Research/verify new opportunities on OFFICIAL provider pages only.
  2. Save verified rows to a JSON file (list of objects, schema in API.md).
  3. python3 update_list.py --add new-verified.json   # validate + merge + rebuild
  4. Push to GitHub main -> Netlify auto-deploys -> API + site update.

Other modes:
  python3 update_list.py --rebuild          # regenerate API + pages from data.json
  python3 update_list.py --check-links      # HEAD-check official URLs, report only
  python3 update_list.py --expire           # list past-deadline rows (never auto-deletes)
  python3 update_list.py --from-feed URL    # merge rows from a JSON feed you control

Validation refuses rows missing name/type/url/source or with a non-ISO
deadline, and never guesses a deadline: leave deadline "" and put the
provider's typical window in "window" (labelled unconfirmed on site).
"""
import argparse, json, re, subprocess, sys, urllib.request, urllib.error
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data.json"
REQUIRED = ["name", "type", "country", "levels", "funding", "description", "url", "source"]
FIELDS = REQUIRED + ["window", "deadline", "kenya", "id", "last_verified", "report_url", "host_country", "host_country_codes", "host_flag_svgs", "eligible_country_codes", "eligibility_scope", "status"]

def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")[:90]

def validate(row, i):
    errs = [f"row {i}: missing {k}" for k in REQUIRED if not str(row.get(k, "")).strip()]
    if row.get("url") and not row["url"].startswith("https://"):
        errs.append(f"row {i}: url must be https official link")
    if row.get("deadline"):
        try: date.fromisoformat(row["deadline"])
        except ValueError: errs.append(f"row {i}: deadline must be YYYY-MM-DD or empty")
    return errs

def normalise(row):
    r = {k: row.get(k, "" if k != "kenya" else False) for k in FIELDS}
    r["id"] = r["id"] or slug(r["name"])
    r["kenya"] = bool(r["kenya"]) or r["country"] == "Kenya"
    from flags import enrich
    enrich(r)  # host/eligible ISO + SVG flags
    r["last_verified"] = r["last_verified"] or date.today().isoformat()
    r["report_url"] = r["report_url"] or (
        "https://github.com/ruto43/fundedpath-africa/issues/new?title=Broken%20link%3A%20"
        + urllib.request.quote(r["name"]))
    return r

def merge(new_rows):
    rows = json.loads(DATA.read_text())
    by_id = {r["id"]: r for r in rows}
    by_url = {r["url"]: r for r in rows if r.get("url")}
    added = updated = 0
    for raw in new_rows:
        r = normalise(raw)
        old = by_id.get(r["id"]) or by_url.get(r["url"])
        if old:
            old.update(r); updated += 1
        else:
            rows.append(r); by_id[r["id"]] = r; added += 1
    DATA.write_text(json.dumps(rows, ensure_ascii=False, indent=1))
    print(f"merged: +{added} new, {updated} updated, total {len(rows)}")
    return rows

def rebuild():
    subprocess.run([sys.executable, str(HERE / "build.py")], check=True)
    meta = json.loads((HERE / "api/meta.json").read_text())
    print(f"API rebuilt: {meta['count']} opportunities, updated_at {meta['updated_at']}")

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--add", metavar="FILE", help="JSON list of verified rows to merge")
    ap.add_argument("--from-feed", metavar="URL", help="JSON feed URL returning a list or {data:[...]}")
    ap.add_argument("--rebuild", action="store_true")
    ap.add_argument("--check-links", action="store_true")
    ap.add_argument("--expire", action="store_true")
    a = ap.parse_args()

    if a.add or a.from_feed:
        if a.add:
            new = json.loads(Path(a.add).read_text())
        else:
            with urllib.request.urlopen(a.from_feed, timeout=30) as resp:
                new = json.loads(resp.read())
        if isinstance(new, dict): new = new.get("data", [])
        errs = [e for i, r in enumerate(new) for e in validate(r, i)]
        if errs:
            print("\n".join(errs)); sys.exit("Refused: fix rows above. Nothing merged.")
        merge(new); rebuild(); return
    if a.check_links:
        rows = json.loads(DATA.read_text()); bad = []
        for r in rows:
            try:
                req = urllib.request.Request(r["url"], method="HEAD",
                        headers={"User-Agent": "FundedPath link check"})
                with urllib.request.urlopen(req, timeout=15) as resp:
                    if resp.status >= 400: bad.append((r["name"], resp.status))
            except Exception as e:
                bad.append((r["name"], str(e)[:80]))
        print(f"checked {len(rows)} official links; problems: {len(bad)}")
        for n, s in bad: print(" -", n, "|", s)
        return
    if a.expire:
        today = date.today().isoformat()
        rows = json.loads(DATA.read_text())
        past = [r for r in rows if r.get("deadline") and r["deadline"] < today]
        print(f"{len(past)} past-deadline rows (review manually, not deleted):")
        for r in past: print(" -", r["deadline"], r["name"])
        return
    rebuild()

if __name__ == "__main__":
    main()
