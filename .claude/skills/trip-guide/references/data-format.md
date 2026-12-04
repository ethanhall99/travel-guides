# Trip JSON format

One JSON object holds a whole guide. `scripts/build_guide.py` embeds it in `assets/template.html`. `assets/examples/202707-banff.json` is a complete, real example; copy it and change the content.

## Top level

| Field | Required | Meaning |
|---|---|---|
| `title` | yes | Big heading on the overview, e.g. "Banff, Lake Louise & Yoho" |
| `brand` | | Top-left name in the header, e.g. "Banff 2027" (defaults to title) |
| `pageTitle` | | Browser tab title, e.g. "Banff Summer 2027" |
| `footer` | | One line, e.g. "Banff · Lake Louise · Yoho — July 2027" |
| `file` | | Output file name, `YYYYMM-place.html` |
| `location` | for sky.py | `{"lat": 51.18, "lon": -115.57, "tz": "America/Edmonton"}` |
| `mapUrl` | | The user's Google Maps list link; adds a "Trip map ↗" nav link and card |
| `facts` | | List of `[label, value]` for the overview strip |
| `legs` | | Bases, in order: `[{"id":"banff","name":"Banff","color":"teal","location":{…}}]`. Omit for a single-base trip |
| `groups` | | Subgroups for split days: `{"ee":{"label":"Ellie & Ethan","color":"orange"}, …}` |
| `easyGroup` | | Key of the subgroup with the elevation cap |
| `elevationCapFt` | | That cap, e.g. 800 |
| `hikeAreas` | | Area names in trip order (hikes page order) |
| `hikes` | | Map of hike key → hike (below) |
| `days` | yes | One entry per calendar day, in order (below) |
| `other` | | Other activities by area (below) |
| `hotels` | | Where to stay (below). Omit to leave the page out |

**Colours.** Legs: `teal`, `blue`, `green`, `slate` (first leg teal, second blue, as in Banff). Groups: `orange`, `purple`, `rose`, `gold` (stronger group orange, easier group purple, as in Banff). Use these names only; they map to light and dark theme colours in the template.

## Hike

```json
"sentinel": {"name": "Sentinel Pass via Larch Valley",
             "url": "https://www.alltrails.com/trail/canada/alberta/sentinel-pass-trail-2",
             "mi": 7.2, "ft": 2411, "diff": "hard", "area": "Moraine Lake"}
```
`mi` may be a string like `"+1.1"` for an add-on. `diff` is AllTrails' word: easy, moderate, hard or strenuous.

## Day

```json
{"date": "2027-07-12", "title": "Moraine Lake", "place": "Moraine Lake", "leg": "banff",
 "sky": {"sunrise": "5:41 am", "sunset": "9:53 pm", "moon": "Waxing gibbous", "illum": 68},
 "sections": [
   {"h": "Sunrise", "groups": [{"items": ["Shuttle to Moraine Lake"]}]},
   {"h": "Morning", "groups": [
      {"who": "ee", "items": [{"hike": "sentinel"}]},
      {"who": "kc", "items": [{"hike": "rockpile"}, {"hike": "mshoreline"}, {"hike": "consolation"}]}]},
   {"h": "Afternoon", "groups": [{"items": [
      {"maps": "Canoe the Bow River", "q": "Banff Canoe Club", "meta": "Banff Canoe Club"},
      "Vermilion Lakes",
      {"hike": "bowfalls"}]}]}]}
```
- Weekday, short date and day number come from `date`; don't add them.
- `title` is the card heading; `place` is the short label under the route-line dot (defaults to title).
- `leg` picks the card colour; the route line shows a two-colour segment on the day the base changes.
- `sky` is written by `scripts/sky.py`; `moon` is one of New moon, Waxing crescent, First quarter, Waxing gibbous, Nearly full, Full moon, Waning gibbous, Last quarter, Waning crescent.
- Section `h`: Sunrise, Morning, Midday, Afternoon, Evening, Sunset, Night, or Ideas (open days).
- A group without `who` is everyone. `"who": "all"` shows an explicit "Everyone" pill; use it only when it helps on a split day. `label` adds a small sub-heading inside a group (e.g. "Hwy 742 drive").

### Items
| Item | Renders as |
|---|---|
| `"Check out"` | plain bullet |
| `{"hike": "key"}` | AllTrails card with "mi · ↑ft · difficulty" |
| `{"hike": "key", "label": "Lakeshore Trail, sunrise over the lake"}` | same link and stats, different wording |
| `{"maps": "Natural Bridge", "q": "Natural Bridge, Yoho National Park", "meta": "lookout"}` | Google Maps search card; `q` is the search (defaults to the name), `meta` the small grey line (defaults to "Maps") |
| `{"name": "…", "url": "https://…", "meta": "…"}` | any other link card; rarely needed |

## Other activities

```json
"other": [{"area": "Town of Banff", "items": [
   {"name": "Banff Gondola", "desc": "Up Sulphur Mountain to the summit boardwalk", "maps": "Banff Gondola"},
   {"name": "Spray Lakes", "desc": "Long reservoir lined with peaks"},
   {"name": "Peyto Lake", "desc": "Short paved path to the viewpoint · 0.8 mi · ↑150 ft", "url": "https://www.alltrails.com/…"}]}]
```
`maps` is the Google Maps search text. An item may instead use `"hike": "key"` to reuse a hike's link and stats (that hike then also appears on the hikes page).

## Hotels

```json
"hotels": {
  "intro": "Two rooms with a king each, or one suite with a king and a second bed in a separate room.",
  "note": "US dollars per night, from each hotel's own booking site on Dec 3, 2026 for these exact dates, 2 adults per room. …",
  "card": "12 hotels with July rates",
  "columns": ["Two rooms with a king", "One suite"],
  "legs": [{"name": "Banff", "leg": "banff", "checkIn": "Sat Jul 10", "checkOut": "Wed Jul 14", "nights": 4,
            "hotels": [{"name": "Peaks Hotel & Suites", "shortlisted": false, "desc": "218 Lynx St, a block off Banff Ave.",
                        "mapsUrl": "https://maps.app.goo.gl/…",
                        "options": [{"usd": 1561, "what": "Standard King ×2"},
                                    {"usd": 944, "what": "Summit One Bedroom Suite: king bedroom, sofa bed in living room"}]}]}]}
```
- `options` lines up with `columns`, one per column. Each option is either a price (`usd` per night for the whole option, `what`, optional `sub`, optional `flag` like "No king") or not available (`na`, optional `sub`).
- The stay total is `usd × nights`, computed by the page.
- A trip with no legs still uses one entry in `hotels.legs` (name it after the base).
- For a hotels-and-links-only trip, set `"columns": []` and leave out `options`; rows then show name, description and Maps link only.
