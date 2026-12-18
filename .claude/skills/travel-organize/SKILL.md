---
name: travel-organize
description: Write researched travel notes into bucketlist/content (the right continent/country folder, continent and home index links) and check that the site builds. Never overwrites existing notes. Does not commit. Use after travel-research, or on its own to file a note.
---

# Travel Organize

Input: one or more finished notes from `travel-research`, each with its name, type, continent, country and any existing path. Output: files written under `bucketlist/content/` and a passing build. Committing is left to `travel-process`.

## Where notes go

One file per note, trips included; never split a trip into files per stop.

- Trips (`type: trip`): `bucketlist/content/Trips/<Name>.md`, whatever continent they're on. Their `continent` and `country` frontmatter still say where they are.
- Single places: `bucketlist/content/<Continent>/<Country>/<Name>.md`
- A single place that spans a border (Patagonia, say): `bucketlist/content/<Continent>/<Name>.md`
- File names: write `and`, not `&` (`Savannah and Tybee Island.md`); the `title` can keep the `&`. An `&` in a file name makes an ugly URL.
- First note on a continent: also create `bucketlist/content/<Continent>/index.md` (frontmatter `title: <Continent>` only).

The home page tabs (by continent and country, and by trip), the folder pages and the `trip` tag page are all built from the notes; don't keep hand-written lists of places.

## Existing notes: append only

Never rewrite or delete existing content. For an existing note, append the `## Update YYYY-MM-DD` section to the end and merge any new tags into the frontmatter `tags` list. If the existing note is a single place that is now a stop of a new trip, still write the trip as its own note and link the existing note from the trip's stop section instead of repeating its research.

## Links

When a note mentions another place that has its own note, link it as `[[Exact Note Name]]`. Don't link a trip's stops to each other; they're sections of the same note. Check for names with `find bucketlist/content -name "*.md"`.

## Check the build

```bash
cd bucketlist && { [ -d node_modules ] || npm ci --no-audit --no-fund; } && npx quartz build
```

Fix any error it reports (usually bad frontmatter). `bucketlist/public` is build output and gitignored.

## Output

The list of files created or appended to, and any note that couldn't be written, with the reason.
