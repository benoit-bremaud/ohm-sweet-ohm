# Deployment diagram — front — where the site runs

Where each artifact of Ohm Sweet Ohm runs and how the nodes talk, from ADR-0003, ADR-0005, `apps/web/wrangler.jsonc`, the `justfile` and `scripts/deploy.sh` at `5b79f83`.

> **Feature**: issue #180 — front conception dossier, epic #161 (front redesign)
> **Source specs**: `apps/web/wrangler.jsonc`, `justfile` (`deploy`, `nightly`),
> `scripts/deploy.sh`, `scripts/check-live.sh`, `scripts/systemd/`
> **Related ADRs**: [ADR-0003 Astro on Cloudflare](../../decisions/0003-web-astro-cloudflare.md)
> (amendment 2026-11-18), [ADR-0004 staging hosting](../../decisions/0004-staging-hosting.md)
> (Neon and Workers Builds kept),
> [ADR-0005 Worker reads Neon through Hyperdrive](../../decisions/0005-worker-reads-neon-through-hyperdrive.md)
> **Realises**: NFR-5, NFR-6 · **See also**: [03-component-web.md](03-component-web.md),
> [catalogue/03-component.md](../catalogue/03-component.md),
> [traceability-matrix.md](../../traceability-matrix.md)

## Context

The redesign of epic #161 changes pages, not runtimes; this diagram fixes the runtime it must fit. There is one environment: staging and production are the same Worker and the same Neon project (ADR-0005), so the diagram has no tier qualifier. Branch previews are drawn because the redesign is reviewed on them. Only binding and variable names appear; the Hyperdrive configuration id, the connection strings and the Neon host stay out. This is the only deployment view of the repository; [catalogue/03-component.md](../catalogue/03-component.md) links here.

## Diagram

```mermaid
---
title: dep — Ohm Sweet Ohm (staging = production)
---
flowchart LR
  subgraph Reader ["«device» Reader's phone, tablet or computer"]
    subgraph Browser ["«executionEnvironment» Web browser"]
      Pages["HTML, CSS, fonts, SVG (no script)"]
    end
  end
  subgraph Edge ["«device» Cloudflare edge"]
    Zone["Cloudflare zone benoitbremaud.fr (TLS, HSTS; zone settings, not a runtime)"]
    subgraph Worker ["«executionEnvironment» Workers isolate: ohm-sweet-ohm-web"]
      WorkerJs["«artifact» Worker bundle (@astrojs/cloudflare server entrypoint)"]
      Assets["«artifact» dist/ (prerendered guides, _headers, CSS, fonts, figures) via ASSETS"]
    end
    subgraph PreviewWorker ["«executionEnvironment» Workers isolate: branch preview"]
      PreviewJs["«artifact» same bundle, built from a branch"]
    end
    HyperdriveNode["«executionEnvironment» Hyperdrive (HYPERDRIVE binding, query cache off)"]
    Builds["«executionEnvironment» Workers Builds"]
  end
  subgraph NeonDev ["«device» Neon, eu-central-1 (scale to zero)"]
    Pg["«executionEnvironment» PostgreSQL: project ohm-sweet-ohm (catalogue)"]
  end
  subgraph GitHubDev ["«device» GitHub"]
    Repo["«artifact» repository benoit-bremaud/ohm-sweet-ohm"]
  end
  subgraph Curator ["«device» Curator's machine"]
    subgraph DockerEnv ["«executionEnvironment» Docker"]
      Renderer["«artifact» schematic renderer (just render)"]
    end
    subgraph NodeEnv ["«executionEnvironment» Node.js 22"]
      Importer["«artifact» apps/importer CLI (pnpm catalogue:import, DATABASE_URL from .env.staging)"]
    end
    subgraph TimerEnv ["«executionEnvironment» systemd user timer ohm-sweet-ohm-nightly (sh, curl)"]
      Nightly["«artifact» scripts/check-live.sh (run by just nightly)"]
    end
  end

  Browser -->|"HTTPS :443, ohm.benoitbremaud.fr (custom domain); plain HTTP :80 still answered (#195)"| Zone
  Zone -->|"route to the Worker"| Worker
  Browser -->|"HTTPS :443, workers.dev"| Worker
  Browser -->|"HTTPS :443, preview URL"| PreviewWorker
  WorkerJs -->|"binding HYPERDRIVE"| HyperdriveNode
  PreviewJs -->|"binding HYPERDRIVE (same configuration)"| HyperdriveNode
  HyperdriveNode -->|"PostgreSQL protocol, pooled"| Pg
  Repo -->|"Cloudflare GitHub App: push to main, push to a branch"| Builds
  Builds -->|"«deploy» on merge to main"| Worker
  Builds -->|"«deploy» wrangler preview on other branches"| PreviewWorker
  Renderer -->|"build/catalogue (files)"| Importer
  Importer -->|"PostgreSQL protocol"| Pg
  Nightly -->|"HTTPS :443, /, the LED block page and its schematic"| Zone
```

## Notes

- **One ingress for readers**: every page goes through the Worker; prerendered guides are served from `dist/` by the `ASSETS` binding without running the server code, block pages run the bundle and reach the database only through `HYPERDRIVE` (NFR-5, NFR-6).
- **HSTS comes from the zone**: the `strict-transport-security` header (`max-age=31536000; includeSubDomains; preload`, website audit 2026-11-28) is set by the Cloudflare zone of the custom domain, not by `middleware.ts` nor `public/_headers` (NFR-6, three places, [03-component-web.md](03-component-web.md)).
- **Two paths into the database**: reads from the edge through Hyperdrive, writes from the curator's machine through the importer, after the gate attestation is verified (`just deploy staging`). Workers Builds never writes to the database: it deploys the Worker on the merge, before the import, so a migration ships expand-first (ADR-0005).
- **Branch previews share production data**: the `previews` block of `wrangler.jsonc` repeats the binding, so a preview of the redesign reads the real catalogue; the redesign cannot test a schema change on a preview without changing production data.
- **Nothing secret in git**: the Neon connection string lives in the git-ignored `.env.staging` and in the Hyperdrive configuration at Cloudflare; the Hyperdrive id in `wrangler.jsonc` is not a secret; Workers Builds authenticates through Cloudflare's GitHub App, so GitHub holds no Cloudflare token.
- **Idle costs nothing**: Neon suspends its compute after 5 minutes and wakes on the next connection; the Worker opens one connection per read and closes it. Migrations belong to the importer; the Worker assumes the schema is there.
- **Port of the database path**: not written here on purpose; it lives in the Hyperdrive configuration, with the connection string, in Cloudflare.
- **Transport gaps** (website audit 2026-11-28): plain HTTP is served without a redirect (#195) and TLS 1.0 and 1.1 are accepted (#182); both are zone settings, outside the Worker and outside this repository.
- **No script on the reader's side**: no page ships JavaScript. The CSP of `astro.config.ts` starts from `default-src 'none'`; Astro adds `script-src 'self'` with the hashes of its own scripts and `style-src 'self'` with the hashes of its inline styles (live headers, 2026-11-29). A redesign that adds a script (search, table of contents highlight) changes NFR-6 and needs its own decision.
- **The nightly check** runs on the curator's machine, not in the cloud: the systemd user timer `ohm-sweet-ohm-nightly` (04:00, catch-up after the machine was off) runs `just nightly`, whose `check-live.sh` step is plain `sh` and `curl`; an outage is seen the next morning at the latest (NFR-5).
- **Hyperdrive pools, it does not cache**: its query cache is off (ADR-0005); the Worker caches the catalogue itself in `lib/catalogue-cache`, checked at most every 5 s.
