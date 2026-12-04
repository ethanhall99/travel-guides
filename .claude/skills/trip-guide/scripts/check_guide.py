#!/usr/bin/env python3
"""Check a trip JSON against the trip-guide rules before building.

Usage: python3 check_guide.py trip.json

Prints ERROR lines (must fix) and WARN lines (look at them, fix unless the
user asked for it). Exits 1 if there are errors.
"""
import json, re, sys
from datetime import date, timedelta

SECTION_NAMES = {"Sunrise", "Morning", "Midday", "Afternoon", "Evening", "Night", "Ideas", "Sunset"}
# Words that characterise a group as weaker. The groups are marked by name and colour only.
PATRONISING = re.compile(r"\b(easy pace|leisurely|gentle|take it easy|for those who|if you're tired|less strenuous|lighter option|relaxed pace)\b", re.I)
FILLER = re.compile(r"\b(tip:|good to know|pro tip|don't miss|must[- ]see|breathtaking|stunning|iconic|hidden gem|one of the (tallest|most|best))\b", re.I)
# Names that are just geography. They read fine as plain text and do not need a Maps link.
GEO = re.compile(r"^(lake|mount|mt\.?|lac)\b|\b(lake|lakes|mountain|mountains|peak|glacier|river|valley|range)$", re.I)
# Words that make a place name an activity, business, lookout or airport, which do get Maps links.
ACTIVITY = re.compile(r"\b(tour|cruise|canoe|kayak|rental|rent|gondola|shuttle|museum|airport|fly|lookout|viewpoint|pull-?out|bridge|market|brewery|cafe|restaurant|hot springs?|zipline|ride|boat|dock|station|centre|center|trailhead)\b", re.I)
def geo_only(name):
    return bool(GEO.search(name.strip())) and not ACTIVITY.search(name)

errors, warns = [], []
def err(m): errors.append(m)
def warn(m): warns.append(m)

def main(path):
    t = json.load(open(path))
    for k in ("title", "days"):
        if not t.get(k):
            err(f"missing top-level '{k}'")
    if errors:
        return report()

    f = t.get("file", "")
    if f and not re.fullmatch(r"\d{6}-[a-z0-9-]+\.html", f):
        warn(f"file name '{f}' does not follow YYYYMM-place.html")

    legs = {l["id"]: l for l in t.get("legs") or []}
    groups = t.get("groups") or {}
    easy = t.get("easyGroup")
    cap = t.get("elevationCapFt")
    if easy and easy not in groups:
        err(f"easyGroup '{easy}' is not in groups")
    hikes = t.get("hikes") or {}

    for k, h in hikes.items():
        for field in ("name", "url", "mi", "ft", "diff", "area"):
            if h.get(field) in (None, ""):
                err(f"hike '{k}' is missing '{field}' (every hike shows distance · elevation gain · difficulty from AllTrails)")
        if h.get("url") and "alltrails.com" not in h["url"]:
            err(f"hike '{k}' links to {h['url']}; hikes link to AllTrails")

    prev = None
    used = set()
    for i, d in enumerate(t["days"]):
        tag = f"day {i+1} ({d.get('date','?')})"
        try:
            dt = date.fromisoformat(d["date"])
        except Exception:
            err(f"{tag}: date must be YYYY-MM-DD")
            continue
        if prev and dt != prev + timedelta(days=1):
            warn(f"{tag}: not the day after the previous card")
        prev = dt
        if legs and d.get("leg") not in legs:
            err(f"{tag}: leg '{d.get('leg')}' is not in legs")
        if not d.get("sky"):
            warn(f"{tag}: no sunrise/sunset/moon (run scripts/sky.py)")
        secs = d.get("sections") or []
        if not secs:
            err(f"{tag}: no sections; split every day into Morning / Afternoon etc.")
        if len(secs) == 1 and secs[0].get("h") not in ("Ideas",):
            warn(f"{tag}: only one section; split into morning and afternoon where you can")
        if easy:
            easy_items = sum(len(g.get("items") or []) for s in secs for g in s.get("groups", []) if g.get("who") == easy)
            if easy_items == 1:
                warn(f"{tag}: {groups[easy]['label']} has one option on a split day; list several")
        for s in secs:
            h = s.get("h", "")
            if h not in SECTION_NAMES:
                warn(f"{tag}: section '{h}' is not one of {sorted(SECTION_NAMES)}")
            whos = [g.get("who") for g in s.get("groups", []) if g.get("who") not in (None, "all")]
            for g in s.get("groups", []):
                who = g.get("who")
                if who and who != "all" and who not in groups:
                    err(f"{tag}: group '{who}' is not in groups")
                items = g.get("items") or []
                nh = sum(1 for it in items if isinstance(it, dict) and it.get("hike"))
                if whos and who and who != "all":
                    if who != easy and nh > 1:
                        warn(f"{tag} {h}: {groups.get(who,{}).get('label',who)} has {nh} hikes; give the stronger group one big hike")
                for it in items:
                    if isinstance(it, str):
                        if "http" in it:
                            err(f"{tag}: URL inside plain text '{it[:40]}'")
                        if len(it) > 70:
                            warn(f"{tag}: long plain item ({len(it)} chars): '{it[:50]}…' (items are short labels)")
                        if PATRONISING.search(it):
                            err(f"{tag}: '{it}' characterises a group; mark groups by name and colour only")
                        if FILLER.search(it):
                            warn(f"{tag}: filler wording in '{it}'")
                        continue
                    if it.get("hike"):
                        k = it["hike"]
                        if k not in hikes:
                            err(f"{tag}: hike '{k}' is not defined in hikes")
                            continue
                        used.add(k)
                        ftv = hikes[k].get("ft")
                        if cap and isinstance(ftv, (int, float)) and ftv > cap:
                            if who == easy:
                                err(f"{tag}: {hikes[k]['name']} gains {ftv} ft, over the {cap} ft cap for {groups[easy]['label']}")
                            elif who in (None, "all"):
                                warn(f"{tag}: shared hike {hikes[k]['name']} gains {ftv} ft, over the {cap} ft cap; keep only if the user OK'd it")
                    elif it.get("maps"):
                        if geo_only(it["maps"]):
                            warn(f"{tag}: Maps link on '{it['maps']}'; lakes, mountains and towns stay plain text")
                    lbl = it.get("label") or it.get("maps") or it.get("name") or ""
                    if PATRONISING.search(lbl):
                        err(f"{tag}: '{lbl}' characterises a group")

    for k in hikes:
        if k not in used and not hikes[k].get("area"):
            warn(f"hike '{k}' is not on any day and has no area")

    for a in t.get("other") or []:
        for o in a.get("items", []):
            if o.get("maps") and geo_only(o["name"]):
                warn(f"other activities: Maps link on '{o['name']}'; lakes and mountains stay plain")
            if o.get("hike") and o["hike"] not in hikes:
                err(f"other activities: hike '{o['hike']}' not defined")

    ho = t.get("hotels")
    if ho:
        cols = ho.get("columns") or []
        for leg in ho.get("legs", []):
            for x in leg.get("hotels", []):
                opts = x.get("options") or []
                if cols and len(opts) != len(cols):
                    err(f"hotel '{x.get('name')}': {len(opts)} options for {len(cols)} columns")
                for o in opts:
                    if "usd" in o and not (isinstance(o["usd"], (int, float)) and o["usd"] > 0):
                        err(f"hotel '{x.get('name')}': usd must be a positive number of US dollars per night")
    return report()

def report():
    for e in errors:
        print("ERROR", e)
    for w in warns:
        print("WARN ", w)
    print(f"{len(errors)} errors, {len(warns)} warnings")
    return 1 if errors else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
