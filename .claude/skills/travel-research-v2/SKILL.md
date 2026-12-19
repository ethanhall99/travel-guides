---
name: travel-research-v2
description: Research one bucket-list note (a city, nature spot, event, or multi-stop trip) and return a finished v2 note tuned to the user's taste profile, a ~5 minute read for deciding whether to go and stitching nearby places into a trip. It leads with must-dos, covers neighborhoods or hikes, notable museums, local foods (no restaurant names), the best time to go, and nearby pairings. It starts by confirming its understanding of the request and writes no files. Use as /travel-research-v2 <name> [city|nature|event|trip], or in place of travel-research.
---

# Travel Research v2

Research one note and return it complete (frontmatter and body), ready for `travel-organize-v2`. Unlike v1, the note is written for **one specific traveler**: read [TASTE-PROFILE.md](TASTE-PROFILE.md) and [PLACES-VISITED.md](PLACES-VISITED.md) first, every time. This skill writes no files, so it is safe to run in parallel subagents.

## Inputs

- **Name**: always the specific place, never the umbrella ("Bwindi", not "African Safari"; "Chiang Mai", not "Thailand"). The exception is a trip, which is researched as one thing.
- **Type**: city, nature, event, or trip (two or more stops done together). For regions and hybrids, pick the type whose sections are most useful.
- **Context**: the user's words about why. This is the strongest signal. If it names an event, season, or activity, that becomes a must-do and gets researched in depth.
- **Continent and country**: work them out yourself if they're missing.
- **Optional links**: fetch them and fold their highlights into the right sections.

## Phase 1: Confirm understanding (before any research)

Skip this phase when called from `travel-process`, which has already confirmed the plan with the user.

No searches and no planning, just a check that you've understood the request:

1. **Play it back** in 2–3 lines, using only the input and your own knowledge:
   ```
   **[Name]**: [type] in [country]
   **Got it:** [one line restating what the user wants]
   **Assuming:** [any assumptions you're making from the input, e.g. "late March–early April"]
   ```
2. **Confirm** with `AskUserQuestion`: "Did I get [Name] right?" Options: **Yes, go** / **Not quite**. The user corrects you through "Other".
3. **Corrections** become context, which outranks the defaults in the taste profile. If the place or type changes, play it back once more. Otherwise, proceed.

**Several notes at once:** one line per note, confirmed in one `AskUserQuestion` call (up to 4 questions per call, batching the rest), then research them all without stopping.

## Hard rules

1. **Lead with must-dos.** The first section is 3–5 must-dos, with the signature experience first (Angels Landing, the Colosseum, Tokyo's shrines).
2. **No itineraries.** No "Day 1 / Day 2", no hour-by-hour plans. (A trip's route between stops is fine.)
3. **No restaurant names.** Describe dishes, cuisines, and food traditions instead.
4. **Never omit, always inform.** Include famous and touristy things, and flag crowds, prices, or tourist-trap dynamics neutrally with *Good to know:* notes.
5. **Be specific.** Every bullet names a real place, dish, trail, or museum. Banned filler: "vibrant", "bustling", "hidden gem", "something for everyone", "rich history", "explore the charming streets", "a must-see". If a bullet would fit anywhere, rewrite it or cut it.
6. **Draft for coverage, then cut.** The first-pass draft can run to about 1,500 words (trips 500 per destination): gather the strongest options so there is something to choose from. Length is enforced afterwards by the `fluff-cutter` agent (see "Cut the draft"), which brings the body to 1000 words or fewer (trips 350 per destination).
7. **Mid-range lodging only**, in USD.
8. **No meta prose.** Nothing about where the idea came from, which skill ran, or what the note contains. The only line about why is the user's own reasons.
9. **Only real links.** Include only URLs you actually found while searching.

## Research

Run these searches in parallel where possible:

| Need | Example query |
|---|---|
| Signature experience | "[place] most famous thing to do", "[park] iconic hike" |
| Local-feel neighborhoods (city) | "[city] best neighborhoods to wander locals", "[city] reddit where locals hang out" |
| Hikes by difficulty (nature) | "[park] best hikes easy moderate strenuous", "[park] quiet scenic walks" |
| Sights, history, and museums | "[place] history sites", "[place] best museums" |
| Local food | "[place] traditional dishes", "[region] regional cuisine" |
| Defining drink culture | "[place] wine / beer / café culture" (keep only if it defines the place) |
| Best time | "[place] best time to visit crowds weather" |
| Trip stitching | "[place] combine with nearby", "[place] day trips", cross-border if relevant |
| Touristy callouts | "[place] overrated tourist trap", "[place] crowds tips" |
| Named event | "[event] [year] dates what to expect" |
| Trip logistics (trip) | "[stop A] to [stop B] how to get", "best time to visit [stops]" |
| Lodging | "[place] average hotel price per night" |

Prefer sources with local knowledge (regional tourism boards, well-regarded travel writers, forum threads from repeat visitors) over generic listicles. Check dates, seasons, and permit or booking rules against official sources.

## Output: frontmatter

Quartz shows `title` as the page heading, so the body has no `# Title` line.

```yaml
---
title: "Kyoto"
description: "One line: what it is and why go"
continent: Asia
country: Japan                 # "Multiple" for cross-border notes
type: city                     # city | nature | event | trip
stops: ["Tokyo", "Kyoto"]      # trips only, in travel order
guide_version: 2
tags:
  - asia
  - japan
  - city                       # trips: "trip", plus a tag for each country
---
```

## Output: body

Shared sections (all types):

```markdown
*[The user's reasons, in their words. Omit this line if they gave none.]*

## Must-dos
1. **[Signature experience]**: what it is and why it's THE thing here. *Good to know:* [crowds, permits, timing].
2. **[Must-do]**: one line on why it fits.
(3–5 total, mixing the signature item with taste-matched picks)

## Quick take
2 sentences: what the place feels like, and why this couple would (or wouldn't) love it.

## Best time to go
- **Best:** [months] because [weather, light, crowds]
- **Shoulder:** [months], with the tradeoff
- **Avoid or know:** [months] because [heat, closures, crowds, prices]
- [Named or major events only, with dates]

## Build a trip around it
- **Time needed:** [X] days minimum, [Y] days ideal
- **Getting in:** nearest major airport(s) or rail hub, plus the transfer time
- **Pairs well with:**
  - **[Nearby place]** ([travel time] by [mode]): why it pairs well
  - (3–4 pairings, crossing borders when it makes sense, mixing similar places with contrasting ones)

<type sections, below>

## Local flavors
- **[Dish / cuisine / tradition]**: what it is, in one line (3–5). No restaurant names.
- **Drinks:** [only if a drink culture defines the place, 1–2 lines]

## Good to know
- Cross-cutting notes: touristy zones, booking or permit systems, etiquette, closures, getting around (2–4)

## Where to stay
- **[Neighborhood / base town]**: why it's a good base for structured wandering (1–2)
- **Mid-range:** $X–Y/night

## Further reading
- [Title](URL): what it covers (3–4 links on culture and things to do, not costs)
```

Type sections go between "Build a trip around it" and "Local flavors":

**City**
```markdown
## Neighborhoods to wander
- **[Neighborhood]**: its character and what you'd do there (3–4, weighted toward where locals spend time; include the touristy core with a note)

## Sights, history & museums
- **[Sight or museum]**: what it is and why. Museums must be well regarded or place-defining. (3–5)

## Outdoors nearby
- **[Viewpoint / park / water outing / nature day trip]**: one line each (2–3)
```

**Nature**
```markdown
## Hikes
- **[Hike]** *(strenuous | moderate | easy, distance, elevation gain, time)*: highlights. *Good to know:* [permits, exposure]. (3–5, spanning difficulty levels; include the big one in hiking-famous places)

## Quiet & scenic
- **[Viewpoint / drive / lake / wildlife spot]**: why it's worth the time (2–4)

## History & culture
- **[Site / museum / heritage]**: only if notable (1–4)

## Base towns
- **[Town]**: character and why you'd stay there (1–3)
```

**Event**
```markdown
## The event
- **When:** [dates or season, year-specific if known; how far ahead to book]
- **Where:** [town(s) or venue]
- **What it's like:** 2–3 lines on atmosphere, scale, and highlights
- *Good to know:* [crowds, best days or times]

## Around the event
- **[Sight / neighborhood / hike / museum]**: what to do between sessions (3–5)
```

**Trip** (one note for the whole trip; never one note per stop)
- Replace "Build a trip around it" with **Trip shape**: the route between stops with travel times, hub airports, one window that works for every stop, realistic total length, and what to book first. Finish with **Extend it** (2–3 pairings beyond the route).
- Must-dos cover the whole trip (3–6).
- After "Trip shape", add one `## [Stop]` section per stop (with `· [Country]` if the trip crosses borders), opening with an italic line on what the stop is for, then that stop's type sections one level down (`###`).
- Local flavors, Good to know, Where to stay, and Further reading are collected at the end, grouped by stop (`### [Stop]`) where it helps.
- If a stop already has its own note, keep its section short and link it with `[[Exact Note Name]]`.

## Quality check before returning

- [ ] The taste profile was read, and the user's context and corrections are reflected in the must-dos.
- [ ] The signature experience is the first must-do.
- [ ] No itinerary, no restaurant names, and no meta prose.
- [ ] Touristy items are included and flagged, not omitted.
- [ ] Every bullet is specific, with no banned filler.
- [ ] Hikes span difficulty levels (nature), or neighborhoods have a local feel (city).
- [ ] "Pairs well with" has 3–5 entries with travel times, favoring places not in PLACES-VISITED.md and marking any visited ones.
- [ ] Museums listed are notable, not gimmicky.
- [ ] Frontmatter is complete, with `guide_version: 2`.
- [ ] The draft went through `fluff-cutter`, or is marked as an uncut draft for the caller (see below).

If research fails (nothing reliable found, or the place is ambiguous), return the reason instead of a note.

## Cut the draft

Once the draft passes the checks above, hand it to the `fluff-cutter` agent (`.claude/agents/fluff-cutter.md`) with the full draft text, and return what it gives back as the finished note.

If you can't start agents (for example, you are yourself running as a subagent), return the draft with the first line `<!-- uncut draft -->` above the frontmatter. The caller must then run `fluff-cutter` on it, and remove that line, before passing the note on.

## Next step

Pass the cut note to `travel-organize-v2`.
