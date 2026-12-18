---
name: travel-ingest
description: Turn a raw travel idea (a place, an event, a rough description, often messy voice-to-text) into a list of specific bucket-list items with type, continent, country, experience and context, and flag items that already have notes. Researches nothing and writes nothing. Use as the first step of travel-process, or on its own to see how an idea would be split up.
---

# Travel Ingest

Input: the user's idea, as typed or dictated. Output: an item list plus duplicate flags. Read only; no web research, no file changes.

## 1. Split the idea into items

Voice-to-text is often wrong. Fix obvious mishearings ("Chiang My" → Chiang Mai) and record each fix so it can be confirmed.

For each item, decide:
- **name**: the specific place, park, town or event. Always the specific place, never the umbrella: "Bwindi", not "African Safari"; "Chiang Mai", not "Thailand". A country or region on its own ("Japan") becomes 3–5 specific items you propose.
- **type**: `city`, `nature` or `event`:
  - city: cities, towns, urban areas
  - nature: parks, landscapes, hikes, islands, outdoor regions
  - event: festivals, tours, cruises, resorts, one-off experiences
- **continent / country**: continents are Africa, Asia, Europe, North America, Oceania, South America, Caribbean, Middle East. Follow the existing folders in `bucketlist/content/` (Turkey is under Asia, for example). Use country `Multiple` for an item that spans countries.
- **experience**: if several items form one trip (a safari, a road trip, a loop), give it a name. Otherwise leave it empty.
- **context**: the user's reasons and interests, taken from their words.

## 2. Check for duplicates

For each item:

```bash
find bucketlist/content -iname "*<keyword>*.md"
grep -ril "<name>" bucketlist/content --include=*.md | head
```

A match means a note with the same place already exists, not just a passing mention in another note. Record its path.

## Output

```yaml
items:
  - name: Kyoto
    type: city
    continent: Asia
    country: Japan
    experience: Japan Spring Trip
    context: temples, food
    existing: null
  - name: Tokyo
    type: city
    continent: Asia
    country: Japan
    experience: Japan Spring Trip
    context: neighborhoods, nightlife
    existing: bucketlist/content/Asia/Japan/Tokyo.md
corrections:
  - heard "key auto", read as Kyoto
```

When run on its own, show the list to the user in the short format `travel-process` uses for its confirmation.
