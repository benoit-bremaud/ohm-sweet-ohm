# Component diagram — catalogue — how Ohm Sweet Ohm is built

> **Feature**: issue #18 — web page (milestone M1); covers the whole M1 slice
> **Source specs**: [docs/WORKPLAN.md](../../../WORKPLAN.md) § Repository layout,
> [01-use-case.md](01-use-case.md)
> **Related ADRs**: [ADR-0001 in-memory search](../../decisions/0001-in-memory-search.md),
> [ADR-0002 schematic rendering](../../decisions/0002-schematic-rendering.md),
> [ADR-0003 Astro on Cloudflare](../../decisions/0003-web-astro-cloudflare.md),
> [ADR-0004 staging hosting](../../decisions/0004-staging-hosting.md) (API part superseded),
> [ADR-0005 Worker reads Neon through Hyperdrive](../../decisions/0005-worker-reads-neon-through-hyperdrive.md)
> **Decisions captured**: the Worker reads the catalogue straight from PostgreSQL through
> Hyperdrive and serves the schematic itself, same origin; there is no API server and no Fly.io
> since 2026-11-23 (ADR-0005); the catalogue folder in git is the source of truth, mirrored into
> PostgreSQL by the importer; the database is a Neon project, the web previews come from Workers
> Builds (issue #19)

## Context

The use-case diagram says what actors want; this diagram says which parts deliver it and which
part may depend on which. The dependency rule holds everywhere: the domain imports nothing, the
database imports the domain, the web app imports the database and the shared schemas.

## Diagram

```mermaid
flowchart TB
  Browser["Browser<br/>(electronics enthusiast)"]

  subgraph Edge ["Cloudflare Workers"]
    Web["apps/web — Astro SSR<br/>pages, /blocks/{slug}/schematic.svg,<br/>prerendered guides"]
    Hyperdrive["Hyperdrive<br/>binding HYPERDRIVE"]
  end

  subgraph CI ["Curator machine (render, import)"]
    Importer["apps/importer — CLI"]
    Renderer["docker/renderer<br/>kicad-cli + Inkscape"]
  end

  subgraph Packages ["Shared packages"]
    Schemas["packages/schemas<br/>meta.yaml reader, blockResponseSchema"]
    Domain["packages/domain<br/>Catalogue, Block, Spec"]
    DB["packages/db<br/>BlockRepository, migrations"]
  end

  Catalogue[("catalogue/<br/>*.kicad_sch + meta.yaml")]
  Postgres[("PostgreSQL<br/>Neon, suspends when idle")]

  Browser -->|"HTML page, img: schematic.svg"| Web
  Web -->|"SQL"| Hyperdrive
  Hyperdrive -->|"pooled reads, query cache off"| Postgres

  Web -. imports .-> Schemas
  Web -. imports .-> Domain
  Web -. imports .-> DB
  Importer -. imports .-> Schemas
  Importer -. imports .-> Domain
  Importer -. imports .-> DB
  DB -. imports .-> Domain

  Renderer -->|"reads"| Catalogue
  Renderer -->|"writes build/…/schematic.svg"| Importer
  Importer -->|"reads"| Catalogue
  Importer -->|"mirrors"| Postgres
```

Solid arrows are runtime calls; dotted arrows are compile-time imports.

## Deployment view

Where each part runs, how the nodes talk, the deploys by Workers Builds and where the secrets live: [front/08-deployment.md](../front/08-deployment.md) (issue #19, amended by ADR-0005 and #180).

## Notes

- **One runtime**: the web app runs in `workerd` (Cloudflare Workers); an isolate-wide
  `CatalogueCache` reloads the catalogue only when its version changes, checked at most every
  5 s.
- **Schematics from the Worker**: the page points `<img src>` at the same origin; the Worker
  serves the SVG as an inert image (sandboxed CSP, `nosniff`, content-hash ETag).
- **No public JSON API**: removed with `apps/api` (ADR-0005); the third-party client of the
  use-case diagram has no entry point until a route is added.
- **The folder is the source of truth**: the importer mirrors `catalogue/` into PostgreSQL
  (ADR-0002, [02-sequence-publish-blocks.md](02-sequence-publish-blocks.md)); the Worker only
  reads.
- **Hosting providers**: Cloudflare (Workers, Workers Builds, Hyperdrive) and Neon (ADR-0005,
  [front/08-deployment.md](../front/08-deployment.md)).
