# Glossary

The domain terms used in the diagrams of Ohm Sweet Ohm, one per row, in alphabetical order (created by issue #180, epic #161).

| Term | Definition | Source |
| --- | --- | --- |
| Base circuit | A reference circuit that groups its variants in a tree (a divider, an LED driver). | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC1 |
| Beginner repairer | A hobbyist with a basic multimeter and a dead object who wants to repair rather than rebuy; a persona of the repairer role. | [user-research.md](design/user-research.md) |
| Bench cheat sheet | The short table at the end of a guide with the readings and thresholds to check at the bench (French: « fiche réflexe »). | `troubleshooting/gabarit.md` |
| Bench repairer | A repairer at the bench, probes in hand, who reads before, during and after the measurement; the owner's persona. | [user-research.md](design/user-research.md) |
| Block | One circuit of the catalogue, with its schematic, specifications, key components and formulas; served at `/blocks/<slug>`. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Catalogue | The curated set of blocks, imported from `catalogue/` into PostgreSQL. | [catalogue/04-class.md](diagrams/catalogue/04-class.md) |
| Catalogue curator | The person who adds a block to the repository and imports it. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC6 |
| Component guide | A troubleshooting guide for one family of parts (resistor, capacitor, diode), built on the guide template. | `troubleshooting/gabarit.md` |
| Current-limited supply | A bench supply whose current limit is set low, so a short cannot burn the board. | guide 00, guide 92 |
| Decision tree | The flowchart of a guide, from a reading to a verdict, written in Mermaid and rendered to SVG (`just trees`). | [design/visual-inventory.md](design/visual-inventory.md) |
| Electronics enthusiast | A reader who builds circuits and browses the catalogue. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md) |
| Failure mode | One way a part fails (open, short, drift, leak), each with its expected reading. | `troubleshooting/gabarit.md` |
| Guide | A French troubleshooting page under `/depannage/<guide>`, prerendered from `troubleshooting/` (ADR-0003). | [troubleshooting/03-component-web.md](diagrams/troubleshooting/03-component-web.md) |
| Hyperdrive | The Cloudflare connection pool through which the Worker reads Neon, query cache off (ADR-0005). | [troubleshooting/08-deployment.md](diagrams/troubleshooting/08-deployment.md) |
| Intermittent fault | A fault that comes and goes, often a dry joint, a cracked track or a temperature-sensitive part. | UC16, guide 03 |
| Learner | A reader who learns or practises the repair method. | [user-research.md](design/user-research.md) |
| Level (1 to 4) | The test levels of a component guide: 1 by the senses, 2 out of circuit, 3 in circuit, 4 with a named instrument. | `troubleshooting/gabarit.md` |
| Lift a leg | Desolder one lead of a part to measure it out of circuit (level 2). | guide 02 |
| Low-voltage scope | The safety scope of the guides: at most 50 V DC and 25 V AC everywhere on the board; a mains device goes to a professional. | guide 00, NFR-4 |
| Marking | The code printed on a part (value, reference, date and lot codes). | UC15, guide 90 |
| Not proven | The verdict when a basic meter cannot show the fault; never reported as « good ». | UC12 extension 5b |
| Portfolio reviewer | A recruiter or peer who judges the author's work from the site. | [user-research.md](design/user-research.md) |
| Rail | A supply line of the board (input, 5 V, 3.3 V), measured to ground. | guide 03 |
| Repairer | Abstract actor: the bench repairer or the beginner repairer. | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md) |
| Short circuit | A rail that reads near 0 Ω to ground or to another rail. | UC13, guide 92 |
| Symptom | What the repairer sees on a failed device (dead, short or blown fuse, a part that heats, no voltage). | UC11, guide 03 |
| Third-party developer | An enthusiast who would reach the catalogue through an API key (no API since ADR-0005). | [catalogue/01-use-case.md](diagrams/catalogue/01-use-case.md), UC5 |
| Worker | The Cloudflare Worker `ohm-sweet-ohm-web` that serves the site. | [troubleshooting/08-deployment.md](diagrams/troubleshooting/08-deployment.md) |
