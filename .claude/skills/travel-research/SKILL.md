---
name: travel-research
description: Research one bucket-list note (a city, nature spot, event, or a whole multi-stop trip) on the web and return the finished note (frontmatter plus type-specific sections, lodging costs and further reading). Writes no files. Use for each note from travel-ingest, or on its own as /travel-research <name> [city|nature|event|trip].
---

# Travel Research

Input: one note (name, type, continent, country, stops for a trip, context), either from `travel-ingest` or from the user (`/travel-research Kyoto city`). If continent, country or context is missing, work out the geography yourself and leave Context as the user's words, or "Added without notes".

Output: the complete note as markdown, ready for `travel-organize`. This skill writes no files, so it is safe to run in parallel subagents, one per note.

## Rules

- No meta prose anywhere in the note: nothing about where the idea came from, how it was added, which skill ran, or what the note contains ("Added via /travel-process", "From the raw ideas list", "This note covers…"). Context is the user's reasons, in their words.
- Research specific places, never the umbrella: "Bwindi", not "African Safari"; "Chiang Mai", not "Thailand".
- A trip is researched as one thing and returned as one note: the route and logistics between stops, one timing that works for all of them, then a section per stop. Don't return separate notes per stop.
- Use the template for the note's type in [references/templates.md](references/templates.md), including its frontmatter.
- Search with type-appropriate queries, for example:
  - city: "<name> best neighborhoods", "<name> top things to do", "day trips from <name>"
  - nature: "<name> best hikes", "<name> must do", "<name> best time to visit"
  - event: "<name> dates <year>", "<name> what to expect", "things to do near <location>"
  - trip: "<stop A> to <stop B> how to get", "<trip> itinerary <n> days", "best time to visit <stops>"
  - lodging: "<name> average hotel price per night"
- Further reading: 4–6 links about culture and things to do, never budget or price-comparison pages. Only include URLs you actually found while searching.
- If a link was given, fetch it and fold its highlights into the right sections.
- For regions and hybrids, choose the type whose sections are most useful. If unsure, say which type you picked and why.
- If the note already exists (from ingest), return only an `## Update YYYY-MM-DD` section with what's new, not a whole note. If only some stops of a new trip already have notes, write the trip anyway and keep those stops' sections short, linking `[[Existing Note]]`.

If research fails (nothing reliable found, ambiguous place), return the reason instead of a note.
