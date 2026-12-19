/loop
Work through the unticked items in `bucketlist/content-v2/inbox.md`, one inbox section at a time, top to bottom. Do the Trips
section last, so trip stops can link to single-place notes that already exist.

**What one item is**
- The checkbox line is the v2 note to write: `<Continent>/<Country>/<Name>.md` under `bucketlist/content-v2/`. The note's
name is the file name without `.md`.
- `also:` sub-bullets are v1 notes merged into this one. Their places are part of the note's scope, not pairings.
- Under a trip, the sub-bullets are its stops, in order. A trip is one note and one unit, never one note per stop.

**Per section**
1. **Research:** start one subagent per unticked item, all in parallel. Each one follows
`.claude/skills/travel-research-v2/SKILL.md` and its `TASTE-PROFILE.md`. Give each subagent:
    - the name
    - the type: read only the `type:` line of the matching v1 note's frontmatter in `bucketlist/content/`; for a merged note
with a new name, pick the type that fits best
    - the continent and country
    - the scope (merged places or trip stops)
    - "Context: none given by the user"

    Tell each subagent:
    - Skip Phase 1.
    - Raw research only. Do NOT read anything under `bucketlist/content/`.
    - Write no files, and return the draft note marked `<!-- uncut draft -->`.
2. **Cut:** run the `fluff-cutter` agent on each draft, in parallel, passing the draft text. Remove the `<!-- uncut draft
-->` line.
3. **Save:** write each note to its path under `bucketlist/content-v2/`. In "Pairs well with" and "Extend it", turn any place
that has a note in `content-v2/` into `[[Exact Note Name]]`, and leave the rest as plain bold text.
4. **Track:**
    - Tick each saved item in the inbox.
    - If an item fails, leave it unticked, add a sub-bullet `  - failed: <reason>`, and carry on with the rest.
    - Change only checkbox and `failed:` lines. Don't rewrite anything else in the inbox.
5. **Report:** one line per note with its body word count (`wc -w` after the frontmatter), plus any failures.

Then move to the next section. When nothing is unticked, set the inbox status line to `- Status: done`. Don't commit or push.