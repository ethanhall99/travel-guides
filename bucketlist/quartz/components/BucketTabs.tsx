// Home page tabs: "By continent" (continents and their countries, from the folder layout)
// and "By trip" (every note with `type: trip`, kept in Trips/; Completed Trips are left out). Built from the notes, so it never needs editing.
import { QuartzComponent, QuartzComponentConstructor, QuartzComponentProps } from "./types"
import { FullSlug, resolveRelative } from "../util/path"
import style from "./styles/bucketTabs.scss"

type Country = { name: string; slug: string; count: number }
type Continent = { name: string; slug: string; countries: Map<string, Country>; count: number }

const SKIP = new Set(["Trips", "Tips", "tags"])

export default (() => {
  const BucketTabs: QuartzComponent = ({ allFiles, fileData }: QuartzComponentProps) => {
    const here = fileData.slug!
    const link = (slug: string) => resolveRelative(here, slug as FullSlug)
    const continents = new Map<string, Continent>()
    const trips: { title: string; desc: string; slug: string; where: string }[] = []

    for (const f of allFiles) {
      const parts = (f.relativePath ?? "").split("/")
      const slugParts = (f.slug ?? "").split("/")
      if (f.frontmatter?.type === "trip" && parts[1] !== "Completed Trips") {
        trips.push({
          title: (f.frontmatter?.title as string) ?? parts[parts.length - 1],
          desc: (f.frontmatter?.description as string) ?? "",
          slug: f.slug!,
          where:
            f.frontmatter?.country && f.frontmatter.country !== "Multiple"
              ? (f.frontmatter.country as string)
              : ((f.frontmatter?.continent as string) ?? ""),
        })
      }
      if (parts.length < 2 || SKIP.has(parts[0]) || parts[parts.length - 1] === "index.md") continue
      const c =
        continents.get(parts[0]) ??
        continents
          .set(parts[0], { name: parts[0], slug: slugParts[0] + "/", countries: new Map(), count: 0 })
          .get(parts[0])!
      c.count++
      if (parts.length >= 3) {
        const k = parts[1]
        const country = c.countries.get(k) ?? { name: k, slug: slugParts.slice(0, 2).join("/") + "/", count: 0 }
        country.count++
        c.countries.set(k, country)
      }
    }

    const sorted = [...continents.values()].sort((a, b) => a.name.localeCompare(b.name))
    trips.sort((a, b) => a.title.localeCompare(b.title))

    return (
      <div class="bucket-tabs">
        <input type="radio" name="bucket-tab" id="bucket-tab-continent" checked />
        <label for="bucket-tab-continent">By continent</label>
        <input type="radio" name="bucket-tab" id="bucket-tab-trip" />
        <label for="bucket-tab-trip">By trip</label>

        <div class="bucket-panel bucket-panel-continent">
          <ul>
            {sorted.map((c) => (
              <li>
                <a class="internal" href={link(c.slug)}>
                  {c.name}
                </a>{" "}
                <span class="bucket-count">{c.count}</span>
                {c.countries.size > 0 && (
                  <ul>
                    {[...c.countries.values()]
                      .sort((a, b) => a.name.localeCompare(b.name))
                      .map((k) => (
                        <li>
                          <a class="internal" href={link(k.slug)}>
                            {k.name}
                          </a>{" "}
                          <span class="bucket-count">{k.count}</span>
                        </li>
                      ))}
                  </ul>
                )}
              </li>
            ))}
          </ul>
        </div>

        <div class="bucket-panel bucket-panel-trip">
          <ul>
            {trips.map((t) => (
              <li>
                <a class="internal" href={link(t.slug)}>
                  {t.title}
                </a>{" "}
                <span class="bucket-count">{t.where}</span>
                {t.desc && <div class="bucket-desc">{t.desc}</div>}
              </li>
            ))}
          </ul>
        </div>
      </div>
    )
  }

  BucketTabs.css = style
  return BucketTabs
}) satisfies QuartzComponentConstructor
