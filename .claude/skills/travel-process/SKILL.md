---
name: travel-process
description: End-to-end: turn a quick travel idea (a place, an event, a rough description, often messy voice-to-text) into researched bucket-list notes and publish them to the bucket-list site. Runs travel-ingest, confirms the plan with the user, then travel-research and travel-organize per note, then logs, commits and pushes. Use when the user runs /travel-process or sends a travel idea to add to the bucket list.
---

# Travel Process

The user's message (the skill arguments, or the message itself) is the idea. Turn it into one note per idea (a multi-stop trip is one note, with a section per stop), published to `https://ethanhall99.github.io/travel-guides/bucketlist/`.

The user is usually on their phone. Keep replies short and scannable.

## 1. Sync

```bash
git pull --rebase --autostash
```

If it fails, say why and stop.

## 2. Ingest

Follow the `travel-ingest` skill on the idea to get the note list, corrections and duplicates.

## 3. Confirm (stop and wait)

Reply with a short plan and end your turn. Do not research until the user answers:

> Here's what I'm thinking:
> **Trip** (1 note): **Japan Spring Trip** · Asia / Japan · "cherry blossoms, temples, food"
> Stops: Tokyo → Kyoto → Kumano Kodo
>
> Heard "Kyoto" from "key auto". **Tokyo** already has its own note: link to it from the trip, or research it again here?

or, for a scouting list:

> **Scouting list** (3 notes), Europe / Norway:
> - **Bergen** · city
> - **Tromsø** · city · northern lights
> - **Geirangerfjord cruise** · event
>
> Good to go?

Apply the user's answer to the list. Skip this step only if the user said to go without confirming ("just go", "no need to check").

## 4. Log to the inbox

Append (never rewrite earlier entries) to `bucketlist/content/inbox.md`:

```markdown
## YYYY-MM-DD · <short title>

> <the user's original message, verbatim>

- Notes: Japan Spring Trip
- Status: researching
```

## 5. Research each note

Follow the `travel-research` skill for each note; a trip is researched as a single note. With 3 or more notes, run them in parallel subagents, one per note; give each its note and tell it to follow `.claude/skills/travel-research/SKILL.md` and return the finished note. A note that fails is recorded and skipped; the others continue.

## 6. Organize

Follow the `travel-organize` skill with every note that came back, so it writes the files and checks the build.

## 7. Close the inbox entry, commit, push

Set the entry's status line to `Status: done`, and make the notes line links: `- Notes: [[Japan Spring Trip]]`. If a note failed, use `Status: partial` and add `- Failed: <note> (<reason>)`.

```bash
git add bucketlist/content
git commit -m "travel: add Japan Spring Trip"
git push
```

If the push is rejected, run `git pull --rebase`. Resolve conflicts in `inbox.md` and the `index.md` files by keeping both sides' lines; for a conflict in a note, keep both versions' sections. Then `git rebase --continue` and push again. Try up to 3 times, then report the failure. Never force-push.

## 8. Report

List the new or updated notes with their live links, which are ready about 2 minutes after the push. The URL is the file path under `content/` with spaces as hyphens and no `.md` (check `bucketlist/public/` after the build if unsure):
`https://ethanhall99.github.io/travel-guides/bucketlist/Asia/Japan/Japan-Spring-Trip`

Mention anything that failed or that you weren't sure about.
