#!/usr/bin/env python3
"""Screenshot every view of a built guide at desktop and phone width.

Usage: python3 preview.py guide.html [outdir]

Saves outdir/{desktop,phone}-{view}.png (full page), and prints any script
errors and any view that scrolls sideways on a phone. Look at the pictures.
Needs Playwright with Chromium.
"""
import os, sys
from playwright.sync_api import sync_playwright

def main():
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    src = "file://" + os.path.abspath(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) == 3 else "preview"
    os.makedirs(out, exist_ok=True)
    problems = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, vp in (("desktop", {"width": 1280, "height": 900}), ("phone", {"width": 390, "height": 844})):
            pg = b.new_page(viewport=vp)
            pg.on("pageerror", lambda e, n=name: problems.append(f"{n}: script error: {e}"))
            pg.goto(src + "#home")
            pg.wait_for_timeout(400)
            views = pg.eval_on_selector_all("[data-nav]", "els=>els.map(e=>e.dataset.nav)")
            for v in views:
                pg.goto(src + "#" + v)
                pg.wait_for_timeout(300)
                pg.screenshot(path=f"{out}/{name}-{v}.png", full_page=True)
                if pg.evaluate("document.documentElement.scrollWidth>innerWidth+1"):
                    problems.append(f"{name}: #{v} scrolls sideways")
            pg.close()
        b.close()
    print("\n".join(problems) or "no script errors, no sideways scrolling")
    print(f"screenshots in {out}/")

if __name__ == "__main__":
    main()
