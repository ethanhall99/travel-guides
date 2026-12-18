---
name: travel-process
description: Turn a quick travel idea (a place, an event, a rough description, often messy voice-to-text) into researched bucket-list notes in bucketlist/content, then commit and push so they appear on the bucket-list site. Use when the user runs /travel-process or sends a travel idea to add to the bucket list.
---

# Travel Process

The user's message (the skill arguments, or the message itself) is the idea. Turn it into one note per specific place, published to `https://ethanhall99.github.io/travel-guides/bucketlist/`.

The user is usually on their phone. Keep replies short and scannable.

## 1. Sync

```bash
git pull --rebase --autostash
```

If it fails, say why and stop.

## 2. Interpret and check for duplicates (no research yet)

Read the idea and work out the items. Voice-to-text is often wrong: fix obvious mishearings ("Chiang My" → Chiang Mai) and note the fix.

For each item, decide:
- **Name**: the specific place, park, town or event. Always the specific place, never the umbrella: "Bwindi", not "African Safari"; "Chiang Mai", not "Thailand". A country or region alone ("Japan") becomes 3–5 specific items you propose.
- **Type**: `city`, `nature` or `event` (see [templates](references/templates.md)).
- **Continent / Country**: continents are Africa, Asia, Europe, North America, Oceania, South America, Caribbean, Middle East. Follow existing folders, e.g. Turkey is under Asia.
- **Experience**: if several items form one trip (a safari, a road trip, a loop), give it a name.
- **Context**: the user's own reasons and interests, taken from their words.

Check for an existing note for each item:

```bash
find bucketlist/content -iname "*<keyword>*.md"
grep -ril "<name>" bucketlist/content --include=*.md | head
```

## 3. Confirm (stop and wait)

Reply with a short plan and end your turn. Do not research until the user answers. Format:

> Here's what I'm thinking:
> - **Kyoto** · city · Asia / Japan · "temples, food"
> - **Kumano Kodo** · nature · Asia / Japan · multi-day trail
> - Experience: **Japan Spring Trip** (both)
>
> Heard "Kyoto" from "key auto". Already have **Tokyo**: skip, or add an update section?
>
> Good to go?

Skip this step only if the user said to go without confirming ("just go", "no need to check").

## 4. Log to the inbox

Append (never rewrite earlier entries) to `bucketlist/content/inbox.md`:

```markdown
## YYYY-MM-DD · <short title>

> <the user's original message, verbatim>

- Items: Kyoto, Kumano Kodo
- Status: researching
```

## 5. Research and write

Research each item with web search, following the type's template in [references/templates.md](references/templates.md). With 3 or more items, research them in parallel with subagents (one per item, each returning the finished note body). Write the files yourself.

Where notes go:
- `bucketlist/content/<Continent>/<Country>/<Name>.md`
- An item that spans countries (e.g. Patagonia, a cross-border cruise): `bucketlist/content/<Continent>/<Name>.md`
- First note on a continent: also create `bucketlist/content/<Continent>/index.md` (frontmatter `title: <Continent>` only) and add it to the "By continent" list in `bucketlist/content/index.md`.

Existing note the user wants updated: never rewrite it. Append a section `## Update YYYY-MM-DD` with the new findings, and add any new tags.

Experiences (several items forming one trip):
- Tag every item `experience/<slug>`. The slug is lowercase with hyphens, `&` → `and`.
- If it is new, create `bucketlist/content/tags/experience/<slug>.md` with `title`, `description` and `continent` in the frontmatter and a one-line description as the body. Add a line `- [[tags/experience/<slug>|<Name>]] — <description>` under `## Experiences` in the continent's `index.md` (create the heading if missing) and under "Multi-stop experiences" in `bucketlist/content/index.md`.

Linking: when a note mentions another place that has a note, link it as `[[Exact Note Name]]`.

## 6. Check the build

```bash
cd bucketlist && { [ -d node_modules ] || npm ci --no-audit --no-fund; } && npx quartz build
```

Fix any error it reports, usually bad frontmatter. Don't commit `bucketlist/public`; it is gitignored.

## 7. Close the inbox entry, commit, push

Set the entry's status line to `Status: done`, followed by `- Notes: [[Kyoto]], [[Kumano Kodo]]`. If an item failed, use `Status: partial` and add `- Failed: <item> (<reason>)`. Write the notes that did succeed.

```bash
git add bucketlist/content
git commit -m "travel: add Kyoto, Kumano Kodo"
git push
```

If the push is rejected, run `git pull --rebase`. Resolve conflicts in `inbox.md` and the `index.md` files by keeping both sides' lines; for a conflict in a note, keep both versions' sections. Then `git rebase --continue` and push again. Try up to 3 times, then report the failure. Never force-push.

## 8. Report

List the new or updated notes with their live links, which are ready about 2 minutes after the push. The URL is the file path under `content/` with spaces as hyphens and no `.md`:
`https://ethanhall99.github.io/travel-guides/bucketlist/Asia/Japan/Kyoto`

Mention anything that failed or that you weren't sure about.
