#!/usr/bin/env python3
"""Fill each day's sunrise, sunset and moon phase in a trip JSON, in place.

Usage: python3 sky.py trip.json

Location for each day: day["location"], else its leg's "location", else the
trip's "location". A location is {"lat": .., "lon": .., "tz": "America/Edmonton"}.
Use where the group sleeps that night. Times are for a flat horizon.
Needs: pip install astral ephem (add --break-system-packages if pip asks).
"""
import json, sys
from datetime import date, datetime
from zoneinfo import ZoneInfo

try:
    from astral import Observer
    from astral.sun import sun
    import ephem
except ImportError:
    sys.exit("pip install astral ephem   (then run again)")

def fmt(t):
    return t.strftime("%-I:%M %p").lower().replace("am", "am").replace("pm", "pm")

def moon(when_utc):
    m = ephem.Moon(ephem.Date(when_utc))
    il = m.phase
    nxt = ephem.Moon(ephem.Date(ephem.Date(when_utc) + 1)).phase
    waxing = nxt > il
    if il < 3:
        name = "New moon"
    elif il >= 99.5:
        name = "Full moon"
    elif il >= 97:
        name = "Nearly full"
    elif 45 <= il <= 55:
        name = "First quarter" if waxing else "Last quarter"
    elif il < 50:
        name = "Waxing crescent" if waxing else "Waning crescent"
    else:
        name = "Waxing gibbous" if waxing else "Waning gibbous"
    return name, round(il)

def main(path):
    t = json.load(open(path))
    legs = {l["id"]: l for l in t.get("legs") or []}
    for d in t["days"]:
        loc = d.get("location") or legs.get(d.get("leg"), {}).get("location") or t.get("location")
        if not loc:
            sys.exit(f"no location for {d['date']}: add trip.location {{lat, lon, tz}}")
        tz = ZoneInfo(loc["tz"])
        day = date.fromisoformat(d["date"])
        s = sun(Observer(loc["lat"], loc["lon"]), date=day, tzinfo=tz)
        six = datetime(day.year, day.month, day.day, 6, tzinfo=tz).astimezone(ZoneInfo("UTC")).replace(tzinfo=None)
        name, il = moon(six)
        d["sky"] = {"sunrise": fmt(s["sunrise"]), "sunset": fmt(s["sunset"]), "moon": name, "illum": il}
        print(d["date"], d["sky"])
    json.dump(t, open(path, "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
