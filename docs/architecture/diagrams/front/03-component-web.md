# Component diagram — front — apps/web as built today

The parts of `apps/web` that serve the guides and the block pages, read from the source at `5b79f83` (2026-11-29), with the direction of every dependency.

> **Feature**: issue #180 — front conception dossier, epic #161 (front redesign)
> **Source specs**: `apps/web/src` (`astro.config.ts`, `content.config.ts`, `middleware.ts`,
> `pages/`, `layouts/`, `components/`, `lib/`), `apps/web/public/_headers`,
> `apps/web/scripts/render-trees.ts`, `scripts/figures/`
> **Related ADRs**: [ADR-0003 Astro on Cloudflare](../../decisions/0003-web-astro-cloudflare.md),
> [ADR-0005 Worker reads Neon through Hyperdrive](../../decisions/0005-worker-reads-neon-through-hyperdrive.md)
> **Realises**: UC3, UC11 to UC18 (content served), NFR-1, NFR-2, NFR-4, NFR-6; NFR-3 to realise
> (phase 4 of #181) · **See also**: [catalogue/03-component.md](../catalogue/03-component.md)
> (whole system, packages), [08-deployment.md](08-deployment.md),
> [07-activity-diagnose-board.md](../troubleshooting/07-activity-diagnose-board.md),
> [traceability-matrix.md](../../traceability-matrix.md)

## Context

The catalogue component diagram covers the whole repository at container level. This one zooms into the one container the redesign of epic #161 will rewrite, `apps/web`, at component level: which module imports which, which run at build time and which at request time. It does not cover the packages' insides (catalogue diagrams 03 and 04) nor where the build runs (deployment).

## Diagram

Every box is a «component» (a module or a page), except the «interface» `CatalogueReader` and the two stores. Solid arrows are compile-time imports, pointing to the module depended upon. Dashed arrows are labelled `build:` (read while `astro build` runs), `runtime:` (on a request) or `«realize»` (the module implements the interface).

```mermaid
---
title: cmp — apps/web (component level, as built on 2026-11-29)
---
flowchart LR
  subgraph Build ["Build-time configuration"]
    AstroCfg["«component» astro.config.ts (CSP, image passthrough)"]
    ContentCfg["«component» content.config.ts (collections guides and guideMenu)"]
    GuideLinks["«component» lib/guide-links (rehypeGuideLinks, GUIDES_DIR, GUIDES_ROUTE)"]
    MermaidText["«component» lib/mermaid-text (remarkMermaidImages)"]
    FlowText["«component» lib/flowchart-text"]
    Trees["«component» lib/mermaid-trees"]
  end
  subgraph Guides ["Guide pages (prerendered)"]
    MenuPage["«component» pages/depannage/index.astro"]
    GuidePage["«component» pages/depannage/[guide].astro"]
    GuidePages["«component» lib/guide-pages"]
    GuideProse["«component» components/GuideProse"]
  end
  subgraph Blocks ["Block pages (on demand)"]
    BlockPage["«component» pages/blocks/[slug].astro"]
    SvgRoute["«component» pages/blocks/[slug]/schematic.svg.ts"]
    BlockParts["«component» components: Breadcrumb, Schematic, SpecTable, KeyComponents, Formulas, SafetyWarning"]
    Format["«component» lib/format"]
    SchematicResp["«component» lib/schematic-response"]
    Catalogue["«component» lib/catalogue (findBlock)"]
    Reader["«interface» CatalogueReader (port, declared in lib/catalogue)"]
    ToResp["«component» lib/to-block-response"]
    Runtime["«component» lib/catalogue-runtime (wiring)"]
    Cache["«component» lib/catalogue-cache"]
    WithConn["«component» lib/with-connection"]
  end
  subgraph Frame ["Frame and edges"]
    Layout["«component» layouts/Page.astro (global.css, CHROME en/fr)"]
    Root["«component» pages/index.ts (302 to /depannage/, on demand)"]
    NotFound["«component» pages/404.astro (on demand)"]
    Middleware["«component» middleware.ts (headers, on-demand routes)"]
    StaticHeaders["«component» public/_headers (headers, /depannage and /depannage/*)"]
  end
  subgraph Packages ["Workspace packages"]
    Domain["«component» @ohm-sweet-ohm/domain"]
    Schemas["«component» @ohm-sweet-ohm/schemas"]
    Db["«component» @ohm-sweet-ohm/db"]
  end
  subgraph Tools ["Authoring tools (outside the build)"]
    RenderTrees["«component» apps/web/scripts/render-trees.ts (just trees, Chromium)"]
    Figures["«component» scripts/figures (just figures, Python)"]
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
  Catalogue --> Reader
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

  Runtime -.->|"«realize»"| Reader
  ContentCfg -.->|"build: glob of the guide READMEs"| GuidesSrc
  GuidePages -.->|"build: astro:content collections"| ContentCfg
  MenuPage -.->|"build: astro:content entry of guideMenu"| ContentCfg
  MermaidText -.->|"build: swaps each Mermaid block for its committed tree SVG"| GuidesSrc
  RenderTrees -.->|"writes the tree SVGs"| GuidesSrc
  Figures -.->|"writes the figure SVGs"| GuidesSrc
  Runtime -.->|"runtime: SQL through env.HYPERDRIVE"| Hyperdrive
  Middleware -.->|"runtime: wraps"| BlockPage
  Middleware -.->|"runtime: wraps"| SvgRoute
  Middleware -.->|"runtime: wraps"| Root
  Middleware -.->|"runtime: wraps"| NotFound
  StaticHeaders -.->|"runtime: served with"| GuidePage
  StaticHeaders -.->|"runtime: served with"| MenuPage
```

## Notes

- **Two page kinds**: the guides and their menu are prerendered at build time from `troubleshooting/` and served as static assets; the block page, its schematic, the root redirect and the 404 page are rendered on demand. The redesign must keep both kinds under one frame (`layouts/Page.astro`).
- **Dependency rule holds**: `lib/catalogue` declares the `CatalogueReader` port and depends on the domain and the schemas only; `lib/catalogue-runtime` is the single wiring module that implements it, reaching `@ohm-sweet-ohm/db` and the `HYPERDRIVE` binding (single egress to the database). No component and no guide module imports `db`.
- **Components take the schemas type** (`BlockResponse`), never the domain classes: the page is a boundary, the domain stays behind `lib/catalogue`.
- **The guide side has no database edge**: nothing in `Guides` or `Build` reaches the network, so a guide page cannot fail at request time beyond the asset server.
- **Three places for the security headers** (NFR-6): `middleware.ts` for every on-demand route, `public/_headers` for the prerendered menu and guides, and the Cloudflare zone for HSTS, which neither file sets (`middleware.ts`, header comment; website audit 2026-11-28). The CSP comes from `astro.config.ts`, as a header on on-demand pages and a `<meta>` on prerendered ones. Only `schematic-response.test.ts` checks a header (`nosniff` and the sandboxed CSP of the SVG); no test checks the headers of a page. The redesign must change the three places together.
- **Authoring tools write into `troubleshooting/`**, not into `apps/web`: `just figures` and `just trees` regenerate committed SVGs. `generate.py --check` and `scripts/figures/test_figures.py` compare the figure generator output with the committed files; `mermaid-trees.test.ts` checks that each tree SVG carries the source-hash mark of its Mermaid block (it does not regenerate the SVG). The illustration style (NFR-1) therefore lives in `scripts/figures/elements.py`, the tree render config and the illustrations `joints.svg` and `indices.svg` (illustration tests of `test_figures.py`), not in the site CSS.
- **Not present today**: no print stylesheet (UC18, NFR-2), no table of contents component (UC14, #192; heading anchors exist), no home page (`pages/index.ts` redirects, UC17), no link to the repository in the frame.
