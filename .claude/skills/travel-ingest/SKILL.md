---
name: travel-ingest
description: Turn a raw travel idea (a place, an event, a trip, a rough description, often messy voice-to-text) into the list of bucket-list notes it should become, with type, continent, country, stops and context, and flag ideas that already have notes. Researches nothing and writes nothing. Use as the first step of travel-process, or on its own to see how an idea would be split up.
---

# Travel Ingest

Input: the user's idea, as typed or dictated. Output: a list of notes to create, plus duplicate flags. Read only: no web research, no file changes.

## One idea, one note

Each thing the user sends becomes one note. A multi-stop trip (a safari across four countries, an Alaska road trip, a city plus a nearby beach town) is **one note** of type `trip`, with its places listed as stops. Never split a trip into a note per stop.

Make separate notes only when the message clearly holds unrelated ideas ("Kyoto, and separately someday Patagonia"). If it's unclear whether places are one trip or several ideas, treat them as one trip and raise it in the confirmation.

## 1. Work out each note

Voice-to-text is often wrong. Fix obvious mishearings ("Chiang My" → Chiang Mai) and record each fix so it can be confirmed.

For each note, decide:
- **name**: a single place gets its specific name: "Bwindi", not "Uganda"; "Chiang Mai", not "Thailand". A trip gets a short descriptive name ("African Safari", "Japan Spring Trip").
- **type**:
  - city: one city, town or urban area
  - nature: one park, landscape, hike, island or outdoor region
  - event: one festival, tour, cruise, resort or one-off experience
  - trip: two or more stops meant to be done together
- **stops** (trips only): the specific places, in a sensible travel order, each with its country. A bare country or region ("Japan") becomes a trip with 3–5 proposed stops.
- **continent / country**: continents are Africa, Asia, Europe, North America, Oceania, South America, Caribbean, Middle East. Follow the existing folders in `bucketlist/content/` (Turkey is under Asia, for example). Use country `Multiple` for a note that spans countries.
- **context**: the user's reasons and interests, taken from their words.

## 2. Check for duplicates

For the note name and every stop:

```bash
find bucketlist/content -iname "*<keyword>*.md"
grep -ril "<name>" bucketlist/content --include=*.md | head
```

A match means a note already covers that place, either as its own note or as a stop section (`## <Stop>`) inside a trip note. A passing mention doesn't count. Record the path.

## Output

```yaml
notes:
  - name: Japan Spring Trip
    type: trip
    continent: Asia
    country: Japan
    stops:
      - {name: Tokyo, country: Japan}
      - {name: Kyoto, country: Japan}
      - {name: Kumano Kodo, country: Japan}
    context: cherry blossoms, temples, food, a few days of hiking
    existing:
      - stop: Tokyo
        path: bucketlist/content/Asia/Japan/Tokyo.md
corrections:
  - heard "key auto", read as Kyoto
```

When run on its own, show the list to the user in the short format `travel-process` uses for its confirmation.
