# Component diagram — troubleshooting — apps/web as built today

The parts of `apps/web` that serve the guides and the block pages, read from the source at `5b79f83` (2026-11-29), with the direction of every dependency.

> **Feature**: issue #180 — front conception dossier, epic #161 (front redesign)
> **Source specs**: `apps/web/src` (`astro.config.ts`, `content.config.ts`, `middleware.ts`,
> `pages/`, `layouts/`, `components/`, `lib/`), `apps/web/scripts/render-trees.ts`,
> `scripts/figures/`
> **Related ADRs**: [ADR-0003 Astro on Cloudflare](../../decisions/0003-web-astro-cloudflare.md),
> [ADR-0005 Worker reads Neon through Hyperdrive](../../decisions/0005-worker-reads-neon-through-hyperdrive.md)
> **Realises**: UC3, UC11 to UC18 (content served), NFR-1 to NFR-6 · **See also**:
> [catalogue/03-component.md](../catalogue/03-component.md) (whole system, packages),
> [08-deployment.md](08-deployment.md), [07-activity-diagnose-board.md](07-activity-diagnose-board.md),
> [traceability-matrix.md](../../traceability-matrix.md)

## Context

The catalogue component diagram covers the whole repository at container level. This one zooms into the one container the redesign of epic #161 will rewrite, `apps/web`, at component level: which module imports which, which run at build time and which at request time. It does not cover the packages' insides (catalogue diagrams 03 and 04) nor where the build runs (deployment).

## Diagram

Solid arrows are compile-time imports, pointing to the module depended upon. Dashed arrows are labelled `build:` (read while `astro build` runs) or `runtime:` (on a request).

```mermaid
---
title: cmp — apps/web (component level, as built on 2026-11-29)
---
flowchart LR
  subgraph Build ["Build-time configuration"]
    AstroCfg["astro.config.ts (CSP, image passthrough)"]
    ContentCfg["content.config.ts (collections guides and guideMenu)"]
    GuideLinks["lib/guide-links (rehypeGuideLinks, GUIDES_DIR, GUIDES_ROUTE)"]
    MermaidText["lib/mermaid-text (remarkMermaidImages)"]
    FlowText["lib/flowchart-text"]
    Trees["lib/mermaid-trees"]
  end
  subgraph Guides ["Guide pages (prerendered)"]
    MenuPage["pages/depannage/index.astro"]
    GuidePage["pages/depannage/[guide].astro"]
    GuidePages["lib/guide-pages"]
    GuideProse["components/GuideProse"]
  end
  subgraph Blocks ["Block pages (on demand)"]
    BlockPage["pages/blocks/[slug].astro"]
    SvgRoute["pages/blocks/[slug]/schematic.svg.ts"]
    BlockParts["components: Breadcrumb, Schematic, SpecTable, KeyComponents, Formulas, SafetyWarning"]
    Format["lib/format"]
    SchematicResp["lib/schematic-response"]
    Catalogue["lib/catalogue (CatalogueReader port, findBlock)"]
    ToResp["lib/to-block-response"]
    Runtime["lib/catalogue-runtime (wiring)"]
    Cache["lib/catalogue-cache"]
    WithConn["lib/with-connection"]
  end
  subgraph Frame ["Frame and edges"]
    Layout["layouts/Page.astro (global.css, CHROME en/fr)"]
    Root["pages/index.ts (302 to /depannage/)"]
    NotFound["pages/404.astro"]
    Middleware["middleware.ts (headers, on-demand pages)"]
    StaticHeaders["public/_headers (headers, /depannage)"]
  end
  subgraph Packages ["Workspace packages"]
    Domain["@ohm-sweet-ohm/domain"]
    Schemas["@ohm-sweet-ohm/schemas"]
    Db["@ohm-sweet-ohm/db"]
  end
  subgraph Tools ["Authoring tools (outside the build)"]
    RenderTrees["scripts/render-trees.ts (just trees, Chromium)"]
    Figures["scripts/figures (just figures, Python)"]
  end
  GuidesSrc[("troubleshooting/ (Markdown, figures, tree SVGs)")]
  Hyperdrive[("HYPERDRIVE binding (Neon)")]

  AstroCfg --> GuideLinks
  AstroCfg --> MermaidText
  MermaidText --> FlowText
  MermaidText --> Trees
  ContentCfg --> GuideLinks
  GuidePage --> GuidePages
  GuidePage --> GuideProse
  GuidePage --> Layout
  GuidePage --> GuideLinks
  MenuPage --> GuideProse
  MenuPage --> Layout
  NotFound --> Layout
  BlockPage --> BlockParts
  BlockPage --> Layout
  BlockPage --> Catalogue
  BlockPage --> Runtime
  BlockPage --> Format
  BlockParts --> Format
  BlockParts --> Schemas
  Format --> Schemas
  SvgRoute --> Runtime
  SvgRoute --> SchematicResp
  SchematicResp --> Catalogue
  Catalogue --> ToResp
  Catalogue --> Schemas
  Catalogue --> Domain
  ToResp --> Domain
  ToResp --> Schemas
  Runtime --> Catalogue
  Runtime --> Cache
  Runtime --> WithConn
  Runtime --> Db
  Runtime --> Domain
  Cache --> Domain
  Db --> Domain
  RenderTrees --> Trees

  ContentCfg -.->|"build: glob of the guide READMEs"| GuidesSrc
  GuidePages -.->|"build: astro:content collections"| ContentCfg
  MermaidText -.->|"build: swaps each Mermaid block for its committed tree SVG"| GuidesSrc
  RenderTrees -.->|"writes the tree SVGs"| GuidesSrc
  Figures -.->|"writes the figure SVGs"| GuidesSrc
  Runtime -.->|"runtime: SQL through env.HYPERDRIVE"| Hyperdrive
  Middleware -.->|"runtime: wraps"| BlockPage
  StaticHeaders -.->|"runtime: served with"| GuidePage
```

## Notes

- **Two page kinds**: the guides and their menu are prerendered at build time from `troubleshooting/` and served as static assets; the block page and its schematic are rendered on demand from the database. The redesign must keep both kinds under one frame (`layouts/Page.astro`).
- **Dependency rule holds**: `lib/catalogue` declares the `CatalogueReader` port and depends on the domain and the schemas only; `lib/catalogue-runtime` is the single wiring module that reaches `@ohm-sweet-ohm/db` and the `HYPERDRIVE` binding (single egress to the database). No component and no guide module imports `db`.
- **Components take the schemas type** (`BlockResponse`), never the domain classes: the page is a boundary, the domain stays behind `lib/catalogue`.
- **The guide side has no database edge**: nothing in `Guides` or `Build` reaches the network, so a guide page cannot fail at request time beyond the asset server.
- **Two places for the security headers**: `middleware.ts` for on-demand pages and `public/_headers` for the prerendered guides (NFR-6); no automated test checks the headers of a page (only `schematic-response.test.ts` covers `nosniff` on the SVG). The redesign must change both together.
- **Authoring tools write into `troubleshooting/`**, not into `apps/web`: `just figures` and `just trees` regenerate committed SVGs; tests compare the generator output with the committed files (`scripts/figures/test_figures.py`, `mermaid-trees.test.ts`). The illustration style (NFR-1) therefore lives in `scripts/figures/elements.py` and the tree render config, not in the site CSS.
- **Not present today**: no print stylesheet (UC18, NFR-2), no table of contents component (UC14, #192), no home page (`pages/index.ts` redirects, UC17), no link to the repository in the frame.
- **Inconsistency to settle**: the edge label of [catalogue/03-component.md](../catalogue/03-component.md) reads « pooled, cached reads », while its own Notes and ADR-0005 disable the Hyperdrive query cache (the Worker caches in `lib/catalogue-cache`). Not fixed here (outside #180); reported to the owner.
