# Glossary

The domain and system terms used in the diagrams of Ohm Sweet Ohm, one per row, in alphabetical order (created by issue #180, epic #161).

| Term | Definition | Source |
| --- | --- | --- |
| API key | A key tied to one GitHub account that would raise a developer's read quota; a later goal, with no entry point since ADR-0005. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC5 |
| Base circuit | A reference circuit that groups its variants in a tree (a divider, an LED driver). | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC1 |
| Beginner repairer | A hobbyist with a basic multimeter and a dead object who wants to repair rather than rebuy; a persona of the repairer role. | [user-research.md](design/user-research.md) |
| Bench cheat sheet | The short list at the end of a guide with the readings and thresholds to check at the bench (French: « aide-mémoire d'établi »). | `troubleshooting/gabarit.md` |
| Bench repairer | A repairer at the bench, probes in hand, who reads before, during and after the measurement; the owner's persona. | [user-research.md](design/user-research.md) |
| Block | One circuit of the catalogue, with its schematic, specifications, key components and formulas; served at `/blocks/<slug>`. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Branch preview | A Worker built by Workers Builds from a branch other than `main`, at its own URL, reading the production catalogue through the same Hyperdrive binding. | [front/08-deployment.md](diagrams/front/08-deployment.md) |
| Catalogue | The curated set of blocks, imported from `catalogue/` into PostgreSQL. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Catalogue cache | The isolate-wide copy of the catalogue held by the Worker (`lib/catalogue-cache`), reloaded only when the catalogue version changes, checked at most every 5 s. | [catalogue/06-sequence-view-block-page.md](diagrams/catalogue/06-sequence-view-block-page.md) |
| Catalogue curator | The person who adds a block to the repository and imports it. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC6 |
| CatalogueReader | The port declared in `lib/catalogue` through which the block pages read the catalogue; `lib/catalogue-runtime` implements it. | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Cloudflare zone | The Cloudflare configuration of the domain `benoitbremaud.fr`: TLS versions, the HTTP to HTTPS redirect and the HSTS header, outside the Worker and outside this repository. | [front/08-deployment.md](diagrams/front/08-deployment.md) |
| Component guide | A troubleshooting guide for one family of parts (resistor, capacitor, diode), built on the guide template. | `troubleshooting/gabarit.md` |
| Content collection | An Astro `astro:content` collection read at build time: `guides` (one entry per guide README) and `guideMenu` (the menu). | [front/03-component-web.md](diagrams/front/03-component-web.md), `apps/web/src/content.config.ts` |
| Content hash | The hash of a block's content, compared by the importer to mirror only what changed and used by the Worker as the ETag of a schematic. | [catalogue/02-sequence-publish-blocks.md](diagrams/catalogue/02-sequence-publish-blocks.md) |
| Current-limited supply | A bench supply whose output current is capped at a set limit, so a short draws at most that current; it still heats the fault and does not protect against overvoltage. | guide 00, guide 92 |
| Decision tree | The flowchart of a guide, from a reading to a verdict, written in Mermaid and rendered to SVG (`just trees`). | [design/visual-inventory.md](design/visual-inventory.md) |
| Difficulty | The level of a block: beginner, intermediate or advanced. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Electronics enthusiast | A reader who builds circuits and browses the catalogue. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md) |
| Extension point | A named step of a use case where another use case may extend it under a condition (« Rails unpowered », « Power-up », « Fault at the bench », « Guide open »). | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC11, UC12 |
| Failure mode | One way a part fails (open, short, drift, leak), each with its expected reading. | `troubleshooting/gabarit.md` |
| Formula | A design formula of a base circuit, shown on the block page with its name and expression. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Frame | The layout shared by every page (`layouts/Page.astro`): header, footer, licences, global CSS. | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Gate attestation | The signed note that `just gate` writes on a commit when every local check passes; `just merge` and `just deploy staging` refuse without it. | [front/08-deployment.md](diagrams/front/08-deployment.md), `justfile` |
| GitHub identity provider | GitHub as the supporting actor that signs a developer in before an API key is issued. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC5 |
| Guide | A French troubleshooting page under `/depannage/<guide>`, prerendered from `troubleshooting/` (ADR-0003). | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Hazardous block | A block that involves a hazardous voltage; its page shows a safety warning before the schematic. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC3 |
| Healthy board | A working board of the same model, measured at the same points with the same meter and range to judge a doubtful reading. | guide 02, guide 03 |
| Hyperdrive | The Cloudflare connection pool through which the Worker reads Neon, query cache off (ADR-0005). | [front/08-deployment.md](diagrams/front/08-deployment.md) |
| Importer | The CLI `apps/importer` that validates the catalogue folder and mirrors it into PostgreSQL, run from the curator's machine. | [catalogue/02-sequence-publish-blocks.md](diagrams/catalogue/02-sequence-publish-blocks.md) |
| Injection | Feeding a rail from a current-limited bench supply, at most at the rail's nominal voltage, every other source removed, so the fault heats where it is. | UC13, guide 92 |
| Instrument page | A page under `troubleshooting/iN_*` that presents one instrument beyond the multimeter (pages i1 to i8; i1 and i2 published). | `troubleshooting/README.md` |
| Intermittent fault | A fault that comes and goes, often a dry joint, a cracked track or a temperature-sensitive part. | UC16, guide 03 |
| Key component | A part that defines a block, given by its part number and its role. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Learner | A reader who learns or practises the repair method. | [user-research.md](design/user-research.md) |
| Level (1 to 4) | The test levels of a component guide: 1 by the senses, 2 out of circuit, 3 in circuit, 4 with a named instrument. | `troubleshooting/gabarit.md` |
| Lift a leg | Desolder one lead of a part to measure it out of circuit (level 2). | guide 02 |
| Low-voltage scope | The safety scope of the guides: at most 50 V DC and 25 V AC everywhere on the board, no built-in mains supply even unplugged; an out-of-scope device goes to a professional. | guide 00, guide 03, NFR-4 |
| Marking | The code printed on a part (value, reference, date and lot codes). | UC15, guide 90 |
| Menu | The page `/depannage/` that lists the guides by family, then the instrument pages and the technique index (`troubleshooting/README.md`). | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Neon | The hosted PostgreSQL service that holds the catalogue (project `ohm-sweet-ohm`, eu-central-1, scale to zero). | [front/08-deployment.md](diagrams/front/08-deployment.md), ADR-0005 |
| Nightly check | `just nightly`, run by a systemd user timer on the curator's machine; its `scripts/check-live.sh` step fetches `/`, the LED block page and its schematic. | [front/08-deployment.md](diagrams/front/08-deployment.md), NFR-5 |
| Not proven | The verdict when a basic meter cannot show the fault; never reported as « good ». | UC12 extension 5b |
| On-demand page | A page rendered by the Worker on each request: the block page, its schematic, the root redirect and the 404 page. | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Portfolio reviewer | A recruiter or peer who judges the author's work from the site. | [user-research.md](design/user-research.md) |
| Prerendered page | A page built once by `astro build` and served as a static asset: the guide menu and the guides. | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Rail | A supply line of the board (input, 5 V, 3.3 V), measured to ground. | guide 03 |
| Regulator | The part that makes one rail from another; measured unpowered between its input and its output as well as to ground. | guide 03, guide 91 |
| Renderer | The Docker image (`kicad-cli`, Inkscape) that turns each KiCad schematic into a cropped SVG (`just render`). | [catalogue/02-sequence-publish-blocks.md](diagrams/catalogue/02-sequence-publish-blocks.md), ADR-0002 |
| Repairer | Abstract actor: the bench repairer or the beginner repairer. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md) |
| Schematic | The KiCad drawing of a block, rendered to SVG and served at `/blocks/<slug>/schematic.svg` as an inert image. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Security headers | The response headers of NFR-6 (HSTS, `nosniff`, `x-frame-options`, referrer and permissions policies, CSP), set in three places: `middleware.ts`, `public/_headers` and the Cloudflare zone. | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Short circuit | A rail that reads near 0 Ω (below 1 Ω both ways) to ground or to another rail. | UC13, guide 92 |
| Source | The cited origin of a block (title and link). | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Spec | A typed specification of a block, numeric with a unit and a range, or one value of a list. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Stage chain | The board seen as stages from input to output; a stage whose input is right and output wrong holds the fault. | guide 03, step 8 |
| Stop conditions | When to stop a diagnosis: out of scope, a damaged lithium battery, a fault under a BGA or in an inner layer, a missing instrument or information, cost, fatigue. | guide 03, « Quand s'arrêter » |
| Suspect | A part the narrowing of the zone points to, confirmed or cleared with its component guide. | [troubleshooting/07-activity-diagnose-board.md](diagrams/troubleshooting/07-activity-diagnose-board.md) |
| Symptom | What the repairer sees on a failed device (dead, short or blown fuse, a part that heats, no voltage). | UC11, guide 03 |
| Technique index | The section of the menu that points each technique to the guides that use it. | `troubleshooting/README.md` |
| Third-party developer | An enthusiast who would reach the catalogue through an API key (no API since ADR-0005). | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC5 |
| Tree SVG | The committed SVG of a decision tree (`arbre-N.svg`), written by `just trees` and marked with the hash of its Mermaid source. | [front/03-component-web.md](diagrams/front/03-component-web.md) |
| Validation status | Whether a block was built and tested or stays theoretical. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Variant | A block derived from a parent block by one change; the variants of a base circuit form its tree. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC2 |
| Worker | The Cloudflare Worker `ohm-sweet-ohm-web` that serves the site. | [front/08-deployment.md](diagrams/front/08-deployment.md) |
| Workers Builds | The Cloudflare build service that builds and deploys the Worker on a push to `main`, and a branch preview on other branches. | [front/08-deployment.md](diagrams/front/08-deployment.md), ADR-0004 |
