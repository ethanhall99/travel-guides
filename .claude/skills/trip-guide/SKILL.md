---
name: trip-guide
description: Build a trip guide web page (overview with route line, day cards split by time of day, hikes by area, other activities, where to stay) for the travel-guides GitHub Pages repo. Use whenever the user wants a guide, itinerary page or trip plan for a trip, hands over a trip spreadsheet, or asks to update a guide in this repo.
---

# Trip guide

Turns a trip spreadsheet or description into one self-contained HTML page in this repo's root. The design lives in `assets/template.html`, which renders everything from one JSON block, so the work is the content, not the HTML.

- `references/data-format.md`: the JSON fields
- `scripts/sky.py`: sunrise, sunset and moon for each day (`pip install astral ephem`)
- `scripts/build_guide.py trip.json out.html`: checks the data and writes the page
- `scripts/preview.py page.html outdir`: desktop and phone screenshots (Playwright)
- `scripts/to_pdf.py page.html out.pdf`: phone-sized PDF, if asked

## Steps

1. **Read the input.** Every tab, including hyperlinks and marks such as an X in a column. Don't add structure the sheet doesn't have.
2. **Ask once** about what the sheet doesn't say:
   - Who's going.
   - Any rules for this trip (for example a group that splits on some days, a limit for part of the group, things to avoid).
   - Hotels: live prices from each hotel's own site, links only, or none. If prices, the room setup.
   - Anything ambiguous in the sheet.
3. **Research.** Hikes: AllTrails URL, miles, elevation gain and difficulty (search with `alltrails.com` as the only domain; direct fetches are blocked). Order each day's stops so nobody backtracks. Hotel prices only from the hotel's own booking site, in USD; if a site shows a human check, skip it and say so.
4. **Write the JSON**, run `sky.py`, then `build_guide.py`.
5. **Preview** and look at the screenshots, phone first.
6. **Deliver.** Put the page in the repo root as `YYYYMM-place.html` (branch and PR unless told otherwise) and give the link: `https://ethanhall99.github.io/travel-guides/<file>`. Never link guides from `index.html` or from each other; they are shared only by link. The bucket list's Guides tab lists every `YYYYMM-place.html` in the root automatically (title from `<title>`), so nothing else needs updating. Never rename or move a published guide; its link has been shared.

## Style

- **Almost no prose.** Short labels ("Check out", "Drive to Springdale, about 2.5 hours"). No taglines, tips, "good to know" boxes, or text explaining the page. Other activities get one line each.
- **Time of day.** Split each day into the sections that apply (Sunrise, Morning, Afternoon, Evening). An open day gets one Ideas section with the options the user listed.
- **Split days** are marked by the subgroup's name and colour only. Never describe or justify a split.
- **Links only where a tap helps.** Hikes link to AllTrails and always show elevation gain. Airports, lookouts, pull-outs and businesses or activities link to Google Maps. Lakes, mountains, towns, roads and generic items get no link.
- **USD only** for prices.
- Apply the user's rules for the trip; if a rule conflicts with the sheet, ask.

## Updating a guide

The data is the `<script type="application/json" id="trip">` block in the page. Edit it and rebuild under the same file name so the shared link keeps working.
