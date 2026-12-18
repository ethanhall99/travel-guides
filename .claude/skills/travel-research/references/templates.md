# Note templates

Every note has this frontmatter (filled from what `travel-ingest` produced). Quartz shows `title` as the page heading, so the body has no `# Title` line.

```yaml
---
title: "Kyoto"
description: "One line: what it is and why go"   # shown in folder and tag listings
continent: Asia
country: Japan                                   # "Multiple" for cross-border notes
type: city                                       # city | nature | event | trip
stops: ["Tokyo", "Kyoto"]                       # trips only, in travel order
tags:
  - asia                                         # continent, lowercase-hyphenated
  - japan                                        # country, lowercase-hyphenated
  - city                                         # type (trips: "trip", plus a country tag per country)
---
```

Choosing the type:
- **city**: cities, towns, urban areas (Cairo, Barcelona, Zanzibar Stone Town)
- **nature**: parks, landscapes, hikes, islands, outdoor regions (Patagonia, Dolomites, Ngorongoro)
- **event**: festivals, tours, cruises, resorts, one-off experiences (Oktoberfest, Yacht Week, a fjord cruise)
- **trip**: two or more stops done together (an African safari, an Alaska loop, Savannah plus Tybee Island). Always one note

For regions or hybrids, choose the type whose sections would be most useful.

Every type ends with **Lodging costs** (budget / mid-range / luxury per night, in USD) and **Further reading**: 4–6 links to guides, blogs or tourism boards about culture and things to do, not budget or price-comparison pages. Each link gets a short note on what it covers. Only include URLs you actually found while searching.

## City

```markdown
## Context
<the user's interests and reasons, in their words>

## Top neighborhoods
- **Name**: character, vibe, who it suits (3–5)

## Top attractions
- **Name**: one or two lines (3–6)

## Nearby towns
- **Name**: distance and why it's worth a day trip (2–3)

## Lodging costs
- Budget: $X–Y/night
- Mid-range: $X–Y/night
- Luxury: $X+/night

## Further reading
- [Title](URL) — what it covers
```

## Nature

```markdown
## Context
<the user's interests and reasons>

## THE thing to do
- **Name**: the signature experience and why

## Top sights
- **Name**: description (3–5)

## Top hikes
- **Name**: difficulty, length/duration, highlights (3–5)

## Nearby towns
- **Name**: role (gateway, lodging, resupply) and distance (1–3)

## Best time to go
- Season, and what changes month to month

## Lodging costs
- Budget / Mid-range / Luxury as above

## Further reading
- [Title](URL) — what it covers
```

## Event

```markdown
## Context
<the user's interests and reasons>

## Event details
- **When**: dates, season or frequency; how far ahead to book
- **Where**: city or town, with a short blurb on the place
- **What it is**: one or two lines on what makes it special

## Nearby attractions
- **Name**: description (3–5)

## Lodging costs
- Budget / Mid-range / Luxury as above

## Further reading
- [Title](URL) — what it covers
```

## Trip

One note for the whole trip. Stop sections use the matching single-place template's sections one level down (`###`), without their own Context, Lodging costs or Further reading; those are collected at the end. See `bucketlist/content/Africa/African Safari.md` for a finished example.

```markdown
## Context
<the user's interests and reasons for the trip as a whole>

## Trip shape
- **Route**: stop → stop → stop, with how you get between them (flights, drives with times, ferries)
- **Hubs**: airports to fly into and out of
- **When**: the window that works for every stop, and why
- **Length**: realistic number of days, and how it could be split if it's long
- **Book first**: permits, lodges or tours that sell out

## <Stop> · <Country, only if the trip spans countries>
*One line on what this stop is for*

### THE thing to do / Top neighborhoods / Event details …
<the sections of that stop's type template>

## Lodging costs
### <Stop>
- Budget / Mid-range / Luxury

## Further reading
### <Stop>
- [Title](URL) — what it covers
```
