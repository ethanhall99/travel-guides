---
name: trip-guide
description: Build a trip guide web page in the style of the Banff 2027 guide (overview with route line, swipeable day cards split into Sunrise/Morning/Afternoon, hikes page by area with AllTrails stats, other activities, where to stay) and add it to the travel-guides GitHub Pages repo. Use this whenever the user wants a travel guide, trip plan, itinerary page or "guide like Banff" for a new trip, hands over a trip spreadsheet, or asks to update an existing guide in this repo, even if they don't say "skill" or "guide".
---

# Trip guide

Turns a trip spreadsheet (or a description) into one self-contained HTML page that looks and reads exactly like the Banff 2027 guide, then puts it in this repo's root so GitHub Pages serves it.

The design is settled. The user spent several rounds getting the Banff guide right, so the job here is to reproduce that design faithfully for new content, not to redesign it. The template, scripts and rules below carry that design; your effort goes into the content: the right days, the right links, accurate hike stats and prose that stays out of the way.

## What's in this skill

- `assets/template.html`: the page. It renders everything from one JSON block, so you never edit HTML or CSS.
- `assets/examples/202707-banff.json`: the finished Banff trip as data. Copy its shape; it is the reference for tone and density.
- `references/data-format.md`: every field of the trip JSON. Read it before writing the JSON.
- `scripts/sky.py`: fills sunrise, sunset and moon phase for each day.
- `scripts/check_guide.py`: checks the JSON against the rules in this file.
- `scripts/build_guide.py`: runs the checker, then writes the page.
- `scripts/preview.py`: screenshots each view at desktop and phone width.
- `scripts/to_pdf.py`: optional phone-sized PDF of a built guide.

Scripts need Python 3; `sky.py` needs `pip install astral ephem`, and `preview.py` / `to_pdf.py` need Playwright with Chromium.

## The repo

- Guides live in the repo root, named `YYYYMM-place.html` from the trip's start month (`202707-banff.html`).
- `index.html` is a "Departures" board that deliberately links to nothing. Guides are shared only by sending their link, so never add a guide to `index.html` or link guides to each other.
- The page link is `https://<owner>.github.io/<repo>/<file>`; for this repo, `https://ethanhall99.github.io/travel-guides/<file>`.

## Workflow

1. **Read the input completely.** For a spreadsheet, read every tab with openpyxl, including hyperlinks (`cell.hyperlink.target`) and marks like an "X" in a column, which in the Banff sheet meant a shortlisted hotel. A trip may have legs (bases) or not; don't invent legs the sheet doesn't have.

2. **Ask once, briefly, about what the sheet can't tell you.** Use the question tool if you have one. Ask only what's missing, usually:
   - Who's going and whether the group splits on some days. If so: each subgroup's label (e.g. "Ellie & Ethan"), which subgroup takes the easier option, and that group's elevation-gain cap (Banff used 800 ft).
   - Hotels for this trip: check live rates on each hotel's own booking site for the exact dates, list hotels with links only, or leave hotels out. If rates, also ask the room setup (Banff: two rooms with a king each, or one suite with a king plus a second bed in a separate room).
   - Anything genuinely ambiguous in the sheet (unclear dates, a day with two conflicting plans).
   Don't ask about colours, layout or which pages to include; those are fixed.

3. **Research.**
   - **Hikes:** get each trail's AllTrails page URL, distance (mi), elevation gain (ft) and difficulty. AllTrails blocks direct fetching, but web search restricted to `alltrails.com` returns the trail page with these numbers in the snippet. Use the trail page's own figure; when an old page and the current one disagree, the current trail page wins. Every hike needs all four values, because the page prints "3.8 mi · ↑784 ft · easy" for each.
   - **Geography:** order each day's stops so nobody drives back past something they skipped (Banff's Yoho day originally put Natural Bridge after Emerald Lake, which is past it). Check drive times and one-way access quirks when a route looks odd.
   - **Hotels (if rates):** use each hotel's own booking engine in a browser for the exact dates and room setup, never aggregator sites. Record rates in US dollars per night (convert and say the rate used), whether tax is included, and sold-out nights. If a site blocks you with a human check, don't try to get past it; mark the hotel "Not checked" and tell the user.

4. **Write the trip JSON.** Follow `references/data-format.md`, starting from a copy of the Banff example. Keep it in your working folder; the built page embeds a copy, so it doesn't need to go in the repo.

5. **Fill the sky:** `python3 scripts/sky.py trip.json`. Give the trip (or each leg, or a day) a `location` with lat, lon and IANA time zone for where the group sleeps that night.

6. **Check, then build:** `python3 scripts/build_guide.py trip.json /path/to/repo/YYYYMM-place.html`. The build stops on errors. Read every warning: fix it, unless it's a rule the user deliberately overrode (in Banff, two shared hikes stay above the cap because the user said so).

7. **Look at it:** `python3 scripts/preview.py <page> <outdir>` and open the screenshots, especially the phone ones and the busiest day card. Fix anything cramped or wrong in the data and rebuild.

8. **Deliver.** Commit the page to the repo root (branch + PR unless the user wants it on main), or hand the user the file to upload if you can't push. Give the page link. Mention that a phone PDF is available (`scripts/to_pdf.py`) if they want one.

## Content rules

These come straight from the user's feedback on the Banff guide. Each one fixed something they disliked, so treat them as the spec.

### Prose: almost none
The guide is a reference people glance at on a phone while travelling. Every extra sentence pushes the useful line off the screen.
- Day items are short labels: "Check out", "Drive to Calgary, about 2 hours", "Shuttle to Moraine Lake". No descriptions like "one of the tallest waterfalls in Canada".
- No taglines, subtitles, "good to know" boxes, tips, explanations of how the page works ("Links go to AllTrails…"), or notes that restate what's on screen.
- Practical facts that change what you do are fine as one plain item ("Wapta Falls Road is eastbound only: drive past, turn around").
- Other activities may have a one-line description each, since that page is for choosing between options.
- The hotels page may have one intro line stating the room setup and one small note saying where the prices came from. That note is the only fine print in the guide.

### Every day has time-of-day sections
Days read best split into `Sunrise`, `Morning`, `Afternoon`, `Evening` (use only the ones that apply). An open day uses one `Ideas` section listing the few options the user named, linked where the link rules allow, with sub-labels like "Hwy 742 drive" for a cluster of stops.

### Split days: names and colours, nothing else
When the group splits, each subgroup gets a block marked with its label and colour. Never describe or justify the split ("at an easy pace", "for those who want a shorter day"); the user found that insulting. The stronger group gets one big hike; the other group gets several options. Easier-group hikes must stay under that group's elevation cap. Shared hikes over the cap are allowed only when the user OKs them.

### Links: only where a tap helps
- **Hikes → AllTrails**, always, with distance · elevation gain · difficulty.
- **Google Maps** for things you need to find: airports, lookouts and pull-outs, and activities or businesses (boat tours, canoe rentals, gondolas, museums, shuttles).
- **No link** for lakes, mountains, towns, roads and generic items (check in, dinner downtown). "Banff Avenue" as a Maps link was explicitly called unhelpful.
- Hotels link to the Google Maps URL from the user's sheet when there is one.

### Hikes page
Every hike, grouped by area (areas in trip order). Hikes on a day are tagged automatically with the day and subgroup, so you only list each hike once in `hikes`.

### Hotels page (when included)
Prices are US dollars only. Columns follow the user's room setup for this trip. Shortlisted hotels (from the sheet) are tagged and sorted first. Cells say plainly when something isn't available ("Sold out Sun Jul 11", "No king rooms left") with one short sub-line if useful, and a "No king"-style flag when an option misses the stated setup.

### Overview
Title, a facts strip (dates, flights, nights per base, who's going), the clickable route line, and one card per page. The template builds the cards and nav from whatever the trip has; pages with no content are left out.

## Updating an existing guide
Rebuild from its JSON if you have it. If you only have the HTML, the trip data is the `<script type="application/json" id="trip">` block inside it: extract it, edit, rebuild with the same file name so the link the group already has keeps working.
