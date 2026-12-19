---
name: travel-organize-v2
description: Write v2 notes from travel-research-v2 into bucketlist/content (the right continent/country folder, or Trips/), link "Pairs well with" places that already have notes, and check that the site builds. When a v1 note of the same name exists, it writes the v2 note alongside it without touching the original. Does not commit. Use after travel-research-v2.
---

# Travel Organize v2

Input: one or more finished v2 notes from `travel-research-v2`, each with its name, type, continent, and country. Output: files written under `bucketlist/content/` and a passing build. Committing is left to the caller (`travel-process`, or the user).

## Where notes go

The same layout as v1:

- Trips (`type: trip`): `bucketlist/content/Trips/<Name>.md`, whatever continent they're on.
- Single places: `bucketlist/content/<Continent>/<Country>/<Name>.md`
- A single place that spans a border: `bucketlist/content/<Continent>/<Name>.md`
- File names: write `and`, not `&`.
- First note on a continent: also create `bucketlist/content/<Continent>/index.md` (frontmatter `title: <Continent>` only).

The home page tabs and folder pages are built from the notes, so don't keep hand-written lists.

## Existing notes: never rewrite

Check for the note first with `find bucketlist/content -name "*.md"`, including name variants ("Rothenburg" vs "Rothenburg ob der Tauber").

- **No note exists:** write `<Name>.md`.
- **A v1 note exists** (no `guide_version: 2`): leave it untouched. Write the v2 note alongside it as `<Name> v2.md`, with `title: "<Name> (v2)"`, so the two can be compared. Replace the v1 note only if the user explicitly asks, and keep its entire old body verbatim under `## Previous research (v1)` at the end.
- **A v2 note exists:** append an `## Update YYYY-MM-DD` section to the end with what's new, and merge any new tags. Never delete content.

## Links

- In "Pairs well with", "Extend it", and anywhere else a place with its own note is mentioned, link it as `[[Exact Note Name]]`. Leave places without notes as plain bold text, and don't create notes for pairings.
- Don't link a trip's stops to each other, since they're sections of the same note.

## Check the build

```bash
cd bucketlist && { [ -d node_modules ] || npm ci --no-audit --no-fund; } && npx quartz build
```

Fix any error it reports (usually bad frontmatter). `bucketlist/public` is build output and gitignored.

## Output

The files created or appended to, the pairings linked to existing notes, the pairings left as plain text (these may be worth adding as ideas), and any note that couldn't be written, with the reason.
