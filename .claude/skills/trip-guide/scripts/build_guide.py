#!/usr/bin/env python3
"""Build a trip guide page from trip JSON and the template.

Usage: python3 build_guide.py trip.json [out.html]

out.html defaults to the trip's "file" field (e.g. 202707-banff.html) in the
current folder. Runs check_guide.py first and stops on errors.
"""
import json, os, subprocess, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "..", "assets", "template.html")

def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = sys.argv[1]
    rc = subprocess.call([sys.executable, os.path.join(HERE, "check_guide.py"), src])
    if rc:
        sys.exit("Fix the errors above, then build again.")
    trip = json.load(open(src))
    out = sys.argv[2] if len(sys.argv) == 3 else trip.get("file") or "guide.html"
    data = json.dumps(trip, ensure_ascii=False, separators=(",", ":"))
    data = data.replace("</", "<\\/")  # keep the JSON from closing its <script> tag
    page = open(TEMPLATE).read()
    page = page.replace("__PAGE_TITLE__", html.escape(trip.get("pageTitle") or trip["title"]))
    page = page.replace("__TRIP_JSON__", data)
    open(out, "w").write(page)
    print(f"wrote {out} ({len(page)//1024} KB)")

if __name__ == "__main__":
    main()
