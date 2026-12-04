# Trip JSON format

`scripts/build_guide.py` embeds one JSON object in `assets/template.html`. Every field except `title` and `days` is optional; the page leaves out whatever is missing.

## Top level

| Field | Meaning |
|---|---|
| `title` | Big heading on the overview |
| `brand` | Name in the header (defaults to title) |
| `pageTitle` | Browser tab title |
| `footer` | One line at the bottom |
| `file` | Output name, `YYYYMM-place.html` |
| `location` | `{"lat":…, "lon":…, "tz":"America/Denver"}` for sky.py |
| `mapUrl` | The user's Google Maps list; adds a "Trip map" link |
| `facts` | `[[label, value], …]` for the overview strip |
| `legs` | Bases in order: `[{"id":"a","name":"…","color":"teal","location":{…}}]`. Leave out for one base |
| `groups` | Subgroups for split days: `{"x":{"label":"Name & Name","color":"orange"}}` |
| `hikeAreas` | Area names in trip order |
| `hikes` | `{key: hike}` |
| `days` | One per calendar day, in order |
| `other` | Other activities by area |
| `hotels` | Where to stay |

Colours: legs `teal`, `blue`, `green`, `slate`; groups `orange`, `purple`, `rose`, `gold`.

## Hike

```json
"key": {"name": "…", "url": "https://www.alltrails.com/trail/…", "mi": 3.3, "ft": 131, "diff": "easy", "area": "…"}
```
`diff` is AllTrails' word. `mi` may be a string such as `"+1.1"` for an add-on.

## Day

```json
{"date": "2027-10-15", "title": "…", "place": "short label for the route line", "leg": "a",
 "sky": {"sunrise": "7:39 am", "sunset": "6:54 pm", "moon": "Full moon", "illum": 100},
 "sections": [
   {"h": "Morning", "groups": [
     {"who": "x", "items": [{"hike": "key"}]},
     {"who": "y", "items": [{"hike": "key2"}, {"hike": "key3"}]}]},
   {"h": "Afternoon", "groups": [{"items": ["Check in", {"maps": "Some Museum"}]}]}]}
```
- Weekday and day number come from `date`. `sky` is filled by `scripts/sky.py`.
- Section `h`: Sunrise, Morning, Midday, Afternoon, Evening, Sunset, Night or Ideas.
- A group without `who` is everyone. `label` adds a small sub-heading inside a group.

Items:
- `"text"`: plain bullet
- `{"hike": "key", "label": "optional other wording"}`: AllTrails card with mi · ↑ft · difficulty
- `{"maps": "Name", "q": "search text", "meta": "small grey line"}`: Google Maps card
- `{"name": "…", "url": "…", "meta": "…"}`: any other link

## Other activities

```json
"other": [{"area": "…", "items": [{"name": "…", "desc": "one line", "maps": "search text"}]}]
```
An item may use `"hike": "key"` or `"url"` instead of `maps`, or no link at all.

## Hotels

```json
"hotels": {"intro": "one line, optional", "note": "where prices came from, optional", "card": "overview card text",
  "columns": ["Option A", "Option B"],
  "legs": [{"name": "…", "leg": "a", "checkIn": "Thu Oct 14", "checkOut": "Mon Oct 18", "nights": 4,
    "hotels": [{"name": "…", "shortlisted": true, "desc": "…", "mapsUrl": "…",
      "options": [{"usd": 420, "what": "room type", "sub": "optional", "flag": "optional"}, {"na": "Sold out", "sub": "optional"}]}]}]}
```
`options` has one entry per column; `usd` is per night and the page multiplies by `nights`. For links only, use `"columns": []` and leave out `options`. A one-base trip still uses one entry in `legs`.
