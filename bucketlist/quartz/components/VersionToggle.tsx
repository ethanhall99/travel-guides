// v1 | v2 switch. Each content folder builds as its own site: content/ at /bucketlist/, content-v2/ at /bucketlist/v2/.
// Links go to the same page in the other version, or its nearest folder that exists there, else the home page.
import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import { FilePath, FullSlug, joinSegments, pathToRoot, simplifySlug, slugifyFilePath } from "../util/path"
import { classNames } from "../util/lang"
import style from "./styles/versionToggle.scss"
import fs from "fs"
import path from "path"

// dir: content folder (relative to bucketlist/); at: where its site is served, relative to /bucketlist/.
const VERSIONS = [
  { label: "v1", dir: "content", at: "" },
  { label: "v2", dir: "content-v2", at: "v2" },
]

// Every page slug a content folder builds: one per note, plus a folder page for each folder.
const slugCache = new Map<string, Set<string>>()
function slugsIn(dir: string): Set<string> {
  const cached = slugCache.get(dir)
  if (cached) return cached
  const slugs = new Set<string>(["index"])
  const root = path.resolve(process.cwd(), dir)
  const walk = (rel: string) => {
    for (const e of fs.readdirSync(path.join(root, rel), { withFileTypes: true })) {
      if (e.name.startsWith(".")) continue
      const p = rel ? `${rel}/${e.name}` : e.name
      if (e.isDirectory()) walk(p)
      else if (e.name.endsWith(".md")) {
        const slug = slugifyFilePath(p as FilePath)
        slugs.add(slug)
        const parts = slug.split("/")
        for (let i = 1; i < parts.length; i++) slugs.add(parts.slice(0, i).join("/") + "/index")
      }
    }
  }
  if (fs.existsSync(root)) walk("")
  slugCache.set(dir, slugs)
  return slugs
}

// The page itself, then each enclosing folder page, then home.
function counterpart(here: FullSlug, slugs: Set<string>): FullSlug {
  const parts = here.split("/")
  if (parts[parts.length - 1] === "index") parts.pop()
  // A v1 folder's "<Name> v2" side-by-side note matches plain "<Name>".
  for (const s of [parts.join("/"), parts.join("/").replace(/-v2$/, "")]) {
    if (s && slugs.has(s)) return s as FullSlug
  }
  while (parts.length > 0) {
    parts.pop()
    const folder = [...parts, "index"].join("/")
    if (slugs.has(folder)) return folder as FullSlug
  }
  return "index" as FullSlug
}

export default (() => {
  const VersionToggle: QuartzComponent = ({ fileData, ctx, displayClass }: QuartzComponentProps) => {
    const here = fileData.slug!
    const dir = path.basename(path.resolve(ctx.argv.directory))
    const current = VERSIONS.find((v) => v.dir === dir) ?? VERSIONS[0]
    // From this site's root up to /bucketlist/.
    const up = current.at ? current.at.split("/").map(() => "..") : []

    return (
      <nav class={classNames(displayClass, "version-toggle")} aria-label="Content version">
        {VERSIONS.map((v) => {
          if (v === current) {
            return (
              <span class="active" aria-current="true">
                {v.label}
              </span>
            )
          }
          const target = simplifySlug(counterpart(here, slugsIn(v.dir)))
          const href =
            joinSegments(pathToRoot(here), ...up, v.at) + "/" + (target === "/" ? "" : target)
          // data-router-ignore: the other version is a separate site, so load it in full.
          return (
            <a href={href} data-router-ignore title={`Switch to ${v.label} notes`}>
              {v.label}
            </a>
          )
        })}
      </nav>
    )
  }

  VersionToggle.css = style
  return VersionToggle
}) satisfies QuartzComponentConstructor
