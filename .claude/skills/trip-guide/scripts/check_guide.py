#!/usr/bin/env python3
"""Check that a trip JSON is complete enough to render.

Usage: python3 check_guide.py trip.json

Only checks data, not taste. Exits 1 on errors.
"""
import json, sys
from datetime import date, timedelta

def main(path):
    t = json.load(open(path))
    errs = []
    if not t.get("title"): errs.append("missing 'title'")
    if not t.get("days"): errs.append("missing 'days'")
    legs = {l["id"] for l in t.get("legs") or []}
    groups = set(t.get("groups") or {}) | {"all"}
    hikes = t.get("hikes") or {}
    for k, h in hikes.items():
        for f in ("name", "url", "mi", "ft", "diff", "area"):
            if h.get(f) in (None, ""):
                errs.append(f"hike '{k}' is missing '{f}'")
    prev = None
    for i, d in enumerate(t.get("days") or []):
        tag = f"day {i+1}"
        try:
            dt = date.fromisoformat(d["date"])
            if prev and dt != prev + timedelta(days=1):
                errs.append(f"{tag}: {d['date']} doesn't follow the day before")
            prev = dt
        except Exception:
            errs.append(f"{tag}: bad or missing date")
        if legs and d.get("leg") not in legs:
            errs.append(f"{tag}: leg '{d.get('leg')}' not in legs")
        for s in d.get("sections") or []:
            for g in s.get("groups") or []:
                if g.get("who") and g["who"] not in groups:
                    errs.append(f"{tag}: group '{g['who']}' not in groups")
                for it in g.get("items") or []:
                    if isinstance(it, dict) and "hike" in it and it["hike"] not in hikes:
                        errs.append(f"{tag}: hike '{it['hike']}' not in hikes")
    for a in t.get("other") or []:
        for it in a.get("items") or []:
            if "hike" in it and it["hike"] not in hikes:
                errs.append(f"other '{it.get('name')}': hike '{it['hike']}' not in hikes")
    cols = len((t.get("hotels") or {}).get("columns") or [])
    for leg in (t.get("hotels") or {}).get("legs") or []:
        for h in leg.get("hotels") or []:
            if cols and len(h.get("options") or []) != cols:
                errs.append(f"hotel '{h['name']}' needs {cols} options, one per column")
    for e in errs: print("ERROR", e)
    print(f"{len(errs)} errors")
    return 1 if errs else 0

if __name__ == "__main__":
    if len(sys.argv) != 2: sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
