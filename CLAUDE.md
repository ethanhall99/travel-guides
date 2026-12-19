# travel-guides

Published at https://ethanhall99.github.io/travel-guides/ by `.github/workflows/pages.yml` on every push to `main`.

- `index.html`: landing page. It deliberately links to nothing; everything else is shared only by URL.
- `YYYYMM-place.html`: single-page trip guides, made with the `trip-guide` skill. Their URLs are shared, so never rename or move them. The bucket list's Guides tab lists them automatically.
- `bucketlist/`: the bucket list, a Quartz site (Obsidian-style: explorer, backlinks, graph, search) served at `/bucketlist/`.
  - `bucketlist/content/`: the notes, as `<Continent>/<Country>/<Place>.md` for places to scout and `Trips/<Trip>.md` for planned trips (`Trips/Completed Trips/` once done), plus `inbox.md` (append-only log of ideas). One note per idea: a multi-stop trip is a single `type: trip` note with a section per stop.
  - `bucketlist/content-v2/`: the v2 notes, same layout, built as a second site at `/bucketlist/v2/`. The v1/v2 switch pinned to the top-right corner (`quartz/components/VersionToggle.tsx`, in the shared header) links each page to the same page in the other version, or its nearest folder there.
  - Everything else in `bucketlist/` is Quartz itself; edit only `quartz.config.ts`, `quartz.layout.ts` and our own components (`BucketTabs`, `VersionToggle`).
  - Preview locally: `cd bucketlist && npx quartz build --serve` (v1), or `-d content-v2` for v2. Each preview is one version alone, so the toggle's link to the other one 404s there.
- `scripts/`: Mac launchers that start a Remote Control session in this repo. Not published.

New bucket-list ideas go through `/travel-process <idea>`, which chains `travel-ingest` → (confirm with the user) → `travel-research` per note → `travel-organize`, then commits and pushes straight to `main`. Each piece can also be run on its own; only `travel-process` commits.
