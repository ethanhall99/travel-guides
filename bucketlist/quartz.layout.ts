import { PageLayout, SharedLayout } from "./quartz/cfg"
import * as Component from "./quartz/components"

// components shared across all pages
export const sharedPageComponents: SharedLayout = {
  head: Component.Head(),
  header: [],
  afterBody: [],
  footer: Component.Footer({
    links: {},
  }),
}

// components for pages that display a single page (e.g. a single note)
export const defaultContentPageLayout: PageLayout = {
  beforeBody: [
    Component.MobileOnly(Component.VersionToggle()), // the phone header row has no room for it
    Component.ConditionalRender({
      component: Component.Breadcrumbs(),
      condition: (page) => page.fileData.slug !== "index",
    }),
    Component.ArticleTitle(),
    Component.ContentMeta(),
    Component.TagList(),
    Component.ConditionalRender({
      component: Component.BucketTabs(),
      condition: (page) => page.fileData.slug === "index",
    }),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.DesktopOnly(Component.VersionToggle()) },
        { Component: Component.Darkmode() },
        { Component: Component.ReaderMode() },
      ],
    }),
    Component.Explorer({
      folderClickBehavior: "collapse", // like Obsidian: tapping a folder opens it in place
      // Inbox, continents A–Z, Tips, Trips; inside Trips, planned trips before Completed Trips. Runs in the browser, so it must be self-contained.
      sortFn: (a, b) => {
        // No inner named functions: the build wraps them in a helper the browser doesn't have.
        const ra = a.slugSegment === "inbox" ? 0 : a.slugSegment === "Tips" ? 2 : a.slugSegment === "Trips" ? 3 : a.slugSegment === "Completed-Trips" ? 5 : a.isFolder ? 1 : 4
        const rb = b.slugSegment === "inbox" ? 0 : b.slugSegment === "Tips" ? 2 : b.slugSegment === "Trips" ? 3 : b.slugSegment === "Completed-Trips" ? 5 : b.isFolder ? 1 : 4
        return (
          ra - rb ||
          a.displayName.localeCompare(b.displayName, undefined, { numeric: true, sensitivity: "base" })
        )
      },
    }),
  ],
  right: [
    Component.Graph(),
    Component.DesktopOnly(Component.TableOfContents()),
    Component.Backlinks(),
  ],
}

// components for pages that display lists of pages  (e.g. tags or folders)
export const defaultListPageLayout: PageLayout = {
  beforeBody: [
    Component.MobileOnly(Component.VersionToggle()), // the phone header row has no room for it
    Component.Breadcrumbs(),
    Component.ArticleTitle(),
    Component.ContentMeta(),
  ],
  left: [
    Component.PageTitle(),
    Component.MobileOnly(Component.Spacer()),
    Component.Flex({
      components: [
        {
          Component: Component.Search(),
          grow: true,
        },
        { Component: Component.DesktopOnly(Component.VersionToggle()) },
        { Component: Component.Darkmode() },
      ],
    }),
    Component.Explorer({
      folderClickBehavior: "collapse", // like Obsidian: tapping a folder opens it in place
      // Inbox, continents A–Z, Tips, Trips; inside Trips, planned trips before Completed Trips. Runs in the browser, so it must be self-contained.
      sortFn: (a, b) => {
        // No inner named functions: the build wraps them in a helper the browser doesn't have.
        const ra = a.slugSegment === "inbox" ? 0 : a.slugSegment === "Tips" ? 2 : a.slugSegment === "Trips" ? 3 : a.slugSegment === "Completed-Trips" ? 5 : a.isFolder ? 1 : 4
        const rb = b.slugSegment === "inbox" ? 0 : b.slugSegment === "Tips" ? 2 : b.slugSegment === "Trips" ? 3 : b.slugSegment === "Completed-Trips" ? 5 : b.isFolder ? 1 : 4
        return (
          ra - rb ||
          a.displayName.localeCompare(b.displayName, undefined, { numeric: true, sensitivity: "base" })
        )
      },
    }),
  ],
  right: [],
}
