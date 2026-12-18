---
name: travel-organize
description: Write researched travel notes into bucketlist/content (the right continent/country folder, experience tag pages, continent and home index links) and check that the site builds. Never overwrites existing notes. Does not commit. Use after travel-research, or on its own to file a note.
---

# Travel Organize

Input: one or more finished notes from `travel-research`, each with its item (name, continent, country, experience, existing path). Output: files written under `bucketlist/content/` and a passing build. Committing is left to `travel-process`.

## Where notes go

- `bucketlist/content/<Continent>/<Country>/<Name>.md`
- Country `Multiple` (an item spanning countries, like Patagonia or a cross-border cruise): `bucketlist/content/<Continent>/<Name>.md`
- First note on a continent: also create `bucketlist/content/<Continent>/index.md` (frontmatter `title: <Continent>` only) and add `- [[<Continent>/index|<Continent>]]` to the "By continent" list in `bucketlist/content/index.md`.

Folder pages list their notes automatically; don't keep hand-written lists of places.

## Existing notes: append only

Never rewrite or delete existing content. For an item with an existing note, append the `## Update YYYY-MM-DD` section to the end and merge any new tags into the frontmatter `tags` list.

## Experiences

When an item has an experience:
- Make sure the note's tags include `experience/<slug>`. The slug is lowercase with hyphens, `&` → `and`.
- If `bucketlist/content/tags/experience/<slug>.md` doesn't exist, create it:
  ```markdown
  ---
  title: "<Experience Name>"
  description: "<one line>"
  continent: <Continent>
  ---

  <one line>
  ```
  Then add `- [[tags/experience/<slug>|<Experience Name>]] — <one line>` under `## Experiences` in the continent's `index.md` (add the heading if missing) and under "Multi-stop experiences" in `bucketlist/content/index.md`.

The tag page lists every stop automatically.

## Links

When a note mentions another place that has a note, link it as `[[Exact Note Name]]`. Check for names with `find bucketlist/content -name "*.md"`.

## Check the build

```bash
cd bucketlist && { [ -d node_modules ] || npm ci --no-audit --no-fund; } && npx quartz build
```

Fix any error it reports (usually bad frontmatter). `bucketlist/public` is build output and gitignored.

## Output

The list of files created or appended to, and any item that couldn't be written, with the reason.
