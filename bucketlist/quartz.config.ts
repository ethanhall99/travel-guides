import { QuartzConfig } from "./quartz/cfg"
import * as Plugin from "./quartz/plugins"

// `npx quartz build -d content-v2` builds the v2 notes as a second site, served at /bucketlist/v2/.
const v2 = process.argv.some((a) => /(^|[\/=])content-v2\/?$/.test(a))

/**
 * Quartz 4 Configuration
 *
 * See https://quartz.jzhao.xyz/configuration for more information.
 */
const config: QuartzConfig = {
  configuration: {
    pageTitle: "Bucket List",
    pageTitleSuffix: "",
    enableSPA: true,
    enablePopovers: true,
    analytics: null,
    locale: "en-US",
    baseUrl: "ethanhall99.github.io/travel-guides/bucketlist" + (v2 ? "/v2" : ""),
    ignorePatterns: ["private", "templates", ".obsidian"],
    defaultDateType: "modified",
    theme: {
      fontOrigin: "googleFonts",
      cdnCaching: true,
      typography: {
        header: "Inter",
        body: "Inter",
        code: "JetBrains Mono",
      },
      colors: {
        lightMode: {
          light: "#ffffff",
          lightgray: "#e3e3e3",
          gray: "#ababab",
          darkgray: "#5c5c5c",
          dark: "#222222",
          secondary: "#8a5cf5",
          tertiary: "#a68af9",
          highlight: "rgba(138, 92, 245, 0.1)",
          textHighlight: "#ffd00066",
        },
        darkMode: {
          light: "#1e1e1e",
          lightgray: "#363636",
          gray: "#666666",
          darkgray: "#dadada",
          dark: "#e8e8e8",
          secondary: "#a88bfa",
          tertiary: "#8a5cf5",
          highlight: "rgba(138, 92, 245, 0.15)",
          textHighlight: "#b3aa0288",
        },
      },
    },
  },
  plugins: {
    transformers: [
      Plugin.FrontMatter(),
      Plugin.CreatedModifiedDate({
        priority: ["frontmatter", "git", "filesystem"],
      }),
      Plugin.SyntaxHighlighting({
        theme: {
          light: "github-light",
          dark: "github-dark",
        },
        keepBackground: false,
      }),
      Plugin.ObsidianFlavoredMarkdown({ enableInHtmlEmbed: false }),
      Plugin.GitHubFlavoredMarkdown(),
      Plugin.TableOfContents(),
      Plugin.CrawlLinks({ markdownLinkResolution: "shortest" }),
      Plugin.Description(),
      // Latex off: "$20–25/night" prices would render as math
    ],
    filters: [Plugin.RemoveDrafts()],
    emitters: [
      Plugin.AliasRedirects(),
      Plugin.ComponentResources(),
      Plugin.ContentPage(),
      Plugin.FolderPage(),
      Plugin.TagPage(),
      Plugin.ContentIndex({
        enableSiteMap: true,
        enableRSS: true,
      }),
      Plugin.Assets(),
      Plugin.Static(),
      Plugin.Favicon(),
      Plugin.NotFoundPage(),
      // Comment out CustomOgImages to speed up build time
      // Plugin.CustomOgImages(),
    ],
  },
}

export default config
