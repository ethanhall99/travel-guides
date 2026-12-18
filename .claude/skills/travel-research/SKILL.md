---
name: travel-research
description: Research one specific bucket-list item (a city, nature spot or event) on the web and return a finished note (frontmatter plus type-specific sections, lodging costs and further reading). Writes no files. Use for each item from travel-ingest, or on its own as /travel-research <name> [city|nature|event].
---

# Travel Research

Input: one item (name, type, continent, country, optional experience, context), either from `travel-ingest` or from the user (`/travel-research Kyoto city`). If continent, country or context is missing, work out the geography yourself and leave Context as the user's words, or "Added without notes".

Output: the complete note as markdown, ready for `travel-organize`. This skill writes no files, so it is safe to run in parallel subagents, one per item.

## Rules

- Research the specific place, never the umbrella: "Bwindi", not "African Safari"; "Chiang Mai", not "Thailand".
- Use the template for the item's type in [references/templates.md](references/templates.md), including its frontmatter.
- Search with type-appropriate queries, for example:
  - city: "<name> best neighborhoods", "<name> top things to do", "day trips from <name>"
  - nature: "<name> best hikes", "<name> must do", "<name> best time to visit"
  - event: "<name> dates <year>", "<name> what to expect", "things to do near <location>"
  - lodging: "<name> average hotel price per night"
- Further reading: 4–6 links about culture and things to do, never budget or price-comparison pages. Only include URLs you actually found while searching.
- If a link was given, fetch it and fold its highlights into the right sections.
- For regions and hybrids, choose the type whose sections are most useful. If unsure, say which type you picked and why.
- If the item has an existing note (from ingest), return only an `## Update YYYY-MM-DD` section with what's new, not a whole note.

If research fails (nothing reliable found, ambiguous place), return the reason instead of a note.
