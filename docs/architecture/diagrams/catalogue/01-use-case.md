# Use case diagram — catalogue — who wants what from Ohm Sweet Ohm

The actor-initiated goals of the whole product, the circuit catalogue and the troubleshooting guides, with the text specification of each scheduled use case.

> **Feature**: issue #1 — use-case diagram (milestone M0); troubleshooting and portfolio goals added by issue #180 (epic #161)
> **Source specs**: [docs/FRAMING.md](../../../FRAMING.md) § Decisions, [docs/WORKPLAN.md](../../../WORKPLAN.md) § M0–M5, [user-research.md](../../design/user-research.md) (personas, needs N1–N14), [troubleshooting/README.md](../../../../troubleshooting/README.md) (menu and reading rules of the guides)
> **Related ADRs**: [ADR-0003](../../decisions/0003-web-astro-cloudflare.md) (guides prerendered, amendment of 2026-11-18), [ADR-0005](../../decisions/0005-worker-reads-neon-through-hyperdrive.md) (no public JSON API)
> **Decisions captured**: base circuits + variant trees, structured filters first, anonymous read + API keys, curated catalogue imported from KiCad; the troubleshooting goals extend this diagram instead of a separate one (owner, MCDA 435/500, #180)
> **Realisations**: UC3 → [06-sequence-view-block-page.md](06-sequence-view-block-page.md), UC6 → [02-sequence-publish-blocks.md](02-sequence-publish-blocks.md), UC11 → [07-activity-diagnose-board.md](../troubleshooting/07-activity-diagnose-board.md) · **Matrix**: [traceability-matrix.md](../../traceability-matrix.md)

## Context

This diagram states the actor-initiated goals of the whole product. The product has two
domains of content: the circuit catalogue (blocks, variants, search, calculator) and the
troubleshooting guides under `/depannage` (epic #79, written in French), which are today the
main content of the site. It also states the goal of the portfolio reviewer, for whom the site
is a showcase of the author's work. It covers the scheduled goals in full and shows later goals
(dashed) so the model leaves room for them. It does not show how the system is built: the web
front-end and importer split belongs to the component diagrams
([03-component.md](03-component.md), [03-component-web.md](../front/03-component-web.md)).

## Diagram

```mermaid
---
title: uc — Ohm Sweet Ohm (catalogue, troubleshooting, showcase)
---
flowchart LR
  Enthusiast(("Electronics enthusiast"))
  Developer(("Third-party developer"))
  Curator(("Catalogue curator"))
  GitHubIdP(("GitHub — identity provider"))
  Repairer(("Repairer (abstract)"))
  BenchRepairer(("Bench repairer — persona: the owner at the bench"))
  BeginnerRepairer(("Beginner repairer — persona: hobbyist with a basic meter"))
  Learner(("Learner — persona: learns the method"))
  PortfolioReviewer(("Portfolio reviewer — persona: recruiter or peer"))

  subgraph SYSTEM ["Ohm Sweet Ohm"]
    subgraph Explore ["Explore domain"]
      UC1(("UC1 Browse base circuits by progression"))
      UC2(("UC2 Explore the variants of a base circuit"))
      UC3(("UC3 Inspect a block"))
      UC7(("UC7 Compare two blocks (v2)"))
      UC8(("UC8 Browse blocks by key component (v2)"))
    end
    subgraph Find ["Find domain"]
      UC4(("UC4 Find blocks matching a need"))
      UC9(("UC9 Describe a need in plain language (v2)"))
      UC10(("UC10 Compute component values"))
    end
    subgraph Access ["Access domain"]
      UC5(("UC5 Obtain an API key (after v1)"))
    end
    subgraph Curate ["Curate domain"]
      UC6(("UC6 Publish a block to the catalogue"))
    end
    subgraph Troubleshoot ["Troubleshooting domain"]
      UC11(("UC11 Start a diagnosis from a symptom"))
      UC12(("UC12 Follow a component guide at the bench"))
      UC13(("UC13 Find a short circuit"))
      UC14(("UC14 Look up a passage or a threshold"))
      UC15(("UC15 Identify a part without a schematic"))
      UC16(("UC16 Find an intermittent fault"))
      UC18(("UC18 Print a guide"))
    end
    subgraph Showcase ["Showcase domain"]
      UC17(("UC17 Review the author's work"))
    end
  end

  Developer -->|"generalizes"| Enthusiast
  BenchRepairer -->|"generalizes"| Repairer
  BeginnerRepairer -->|"generalizes"| Repairer
  Repairer --> UC11
  Repairer --> UC12
  Repairer --> UC13
  Repairer --> UC15
  Repairer --> UC16
  BenchRepairer --> UC14
  Learner --> UC11
  Learner --> UC12
  PortfolioReviewer --> UC17
  UC13 -.->|"«extend» [a rail reads a short or a doubtful low reading] at Rails unpowered"| UC11
  UC13 -.->|"«extend» [the supply stays in current limit near 0 V or at the adapter's nominal current, or a part heats] at Power-up"| UC11
  UC16 -.->|"«extend» [the fault does not show at the bench] at Fault at the bench"| UC11
  UC18 -.->|"«extend» [the reader wants the guide on paper] at Guide open"| UC12
  Enthusiast --> UC1
  Enthusiast --> UC2
  Enthusiast --> UC3
  Enthusiast --> UC4
  Enthusiast -.-> UC7
  Enthusiast -.-> UC8
  Enthusiast -.-> UC9
  Enthusiast --> UC10
  Developer -.-> UC5
  UC5 --- GitHubIdP
  Curator --> UC6

  classDef planned stroke-dasharray: 5 5
  class UC5,UC7,UC8,UC9 planned
```

## Use case specifications (v1)

### UC1 — Browse base circuits by progression (planned, M2)

- **Primary actor**: Electronics enthusiast.
- **Precondition**: none.
- **Minimal guarantee**: no data is altered.
- **Success guarantee**: the enthusiast sees the base circuits ordered from simplest to most complex, each with its difficulty level.
- **Main success scenario**:
  1. The enthusiast asks for the list of base circuits.
  2. The system lists them in progression order, with name, difficulty and number of variants.
  3. The enthusiast picks a base circuit (continues with UC2).
- **Extensions**:
  - 2a. The catalogue is empty: the system says so; the use case ends with the minimal guarantee.

### UC2 — Explore the variants of a base circuit (planned, M2)

- **Primary actor**: Electronics enthusiast.
- **Precondition**: none.
- **Minimal guarantee**: no data is altered.
- **Success guarantee**: the enthusiast sees a block, its direct variants and what each variant changes, and can move up or down the variant tree.
- **Main success scenario**:
  1. The enthusiast opens a block.
  2. The system shows the block and the path from its base circuit (breadcrumb).
  3. The system lists its direct variants, each with a short description of the change and the specs that differ from the block.
  4. The enthusiast opens a variant or goes back up the path; steps 2–4 repeat.
- **Extensions**:
  - 1a. The block does not exist: the system reports it; the use case ends with the minimal guarantee.
  - 3a. The block has no variant: the system says so and keeps the path to go back up.

### UC3 — Inspect a block (planned, M1)

- **Primary actor**: Electronics enthusiast.
- **Precondition**: none.
- **Minimal guarantee**: no data is altered.
- **Success guarantee**: the enthusiast has the information needed to judge whether to build the block.
- **Main success scenario**:
  1. The enthusiast opens a block.
  2. The system shows the rendered schematic, the typed specs with units, the difficulty, the key components, the cited source, the validation status (tested or theoretical) and the design formulas of its base circuit.
- **Extensions**:
  - 1a. The block does not exist: the system reports it; the use case ends with the minimal guarantee.
  - 2a. The block involves hazardous voltage: the system shows a safety warning before the schematic.
  - 2b. The schematic rendering is unavailable: the system shows every other piece of information and says the schematic is missing.

### UC4 — Find blocks matching a need (planned, M3)

- **Primary actor**: Electronics enthusiast.
- **Precondition**: none.
- **Minimal guarantee**: no data is altered; an invalid criterion is reported, never silently ignored.
- **Success guarantee**: the enthusiast gets the blocks whose specs satisfy every criterion given.
- **Main success scenario**:
  1. The enthusiast states criteria: base circuit, numeric ranges on specs (with units), difficulty, key component, keywords.
  2. The system returns the matching blocks, each with the specs that matched.
  3. The enthusiast inspects one (continues with UC3).
- **Extensions**:
  - 1a. A criterion uses an unknown parameter or an incompatible unit: the system rejects the request and explains which criterion is invalid.
  - 2a. No block matches: the system says so and keeps the criteria so they can be relaxed.

### UC5 — Obtain an API key (planned, after v1)

- **Primary actor**: Third-party developer.
- **Supporting actor**: GitHub, as identity provider.
- **Precondition**: none.
- **Minimal guarantee**: no key is issued without being recorded; a GitHub account never holds more than one active key; anonymous read access keeps working.
- **Success guarantee**: the developer holds exactly one active key, tied to their GitHub account, that raises their read quota.
- **Main success scenario**:
  1. The developer signs in with their GitHub account.
  2. The developer requests a key.
  3. The system issues the key and shows it once.
  4. The developer uses it on read requests and benefits from the higher quota.
- **Extensions**:
  - 1a. GitHub sign-in fails or is refused: no key is issued; the use case ends with the minimal guarantee.
  - 2a. The account already holds an active key: the system revokes it and issues a new one (rotation), so the quota stays attached to the account and a new key never resets it.
  - 4a. The developer exceeds the quota: the system refuses further requests until the quota window resets and says when.

### UC6 — Publish a block to the catalogue (planned, M1)

- **Primary actor**: Catalogue curator.
- **Precondition**: the curator has write access to the catalogue repository.
- **Minimal guarantee**: an invalid block never reaches the catalogue; the published catalogue stays unchanged.
- **Success guarantee**: the block and its rendered schematic are available to readers, and, for a variant, its link to its parent block.
- **Main success scenario**:
  1. The curator adds a block: a KiCad schematic and its metadata (base circuit, parent block if it is a variant, typed specs, difficulty, key components, source, validation status).
  2. The system validates the metadata against the parameters defined for the base circuit.
  3. The system renders the schematic.
  4. The system publishes the block, replacing any previous version of it.
- **Extensions**:
  - 2a. The metadata is invalid (unknown parameter, wrong unit, missing parent, cycle in the variant tree): the system reports every error; the use case ends with the minimal guarantee.
  - 3a. Rendering fails: the system reports it; the use case ends with the minimal guarantee.

### UC10 — Compute component values (planned, M4)

- **Primary actor**: Electronics enthusiast.
- **Precondition**: none.
- **Minimal guarantee**: no data is altered; an invalid input is reported, never turned into a silently wrong value.
- **Success guarantee**: the enthusiast has component values buildable with standard parts, the real result they give, and every warning that applies.
- **Main success scenario**:
  1. The enthusiast opens the calculator of a base circuit, from the calculators index or from a block page, where it is prefilled with the block's values.
  2. The enthusiast chooses a calculation mode offered by the base circuit, for example "target output to component values" or "component values to result".
  3. The enthusiast enters the known values, in the catalogue notation (`4.7k`, `20 mA`) or from presets (LED colour, common supplies, microcontroller pin limits).
  4. The system computes the exact values, rounds them to the chosen standard series (E12 or E24), and shows the real result with its deviation, the power dissipated in each resistor, and the formula step by step with the values substituted.
  5. The system runs the base circuit's checks and shows each warning with its reason.
  6. The enthusiast copies a shareable link that reproduces the calculation.
- **Extensions**:
  - 3a. A value is invalid or uses a unit of the wrong quantity: the system reports it on its field; the use case ends with the minimal guarantee.
  - 4a. The request has no physical solution (an output above the input of a divider, an LED forward voltage above the supply): the system explains why; the use case ends with the minimal guarantee.
  - 5a. A check fails (resistor power above its rating, LM317 dropout not met, transistor not saturated, current above an LED or pin limit): the system shows the values with the warning, never hides them.

## Use case specifications (troubleshooting and showcase)

The guides are French content (`CLAUDE.md`, Language); the specifications name them by number (guide 03 is `troubleshooting/03_methode/`). Each status says what the published guides already deliver and what the redesign of epic #161 still has to add. Needs N1–N14 are the candidate needs of [user-research.md](../../design/user-research.md); NFR ids are defined in [traceability-matrix.md](../../traceability-matrix.md).

### UC11 — Start a diagnosis from a symptom (partly shipped: guide 03; entry by symptom planned, epic #161)

- **Level**: user goal.
- **Primary actor**: Repairer (bench or beginner); also Learner.
- **Stakeholders and interests**: repairer — a first move and an order of operations, no damage to the board, no injury; author — the method is applied as written and the low-voltage scope is never bypassed.
- **Precondition**: none.
- **Trigger**: a device fails and the repairer opens the site with its symptom (dead, short or blown fuse, a part that heats, no voltage).
- **Minimal guarantee**: the low-voltage scope (50 V DC, 25 V AC, everywhere on the board; a board whose mains supply is built in is out of scope, even unplugged) and the stop for an out-of-scope device are shown before any measurement; no step asks to power normally a board whose rail reads as a short or whose regulator reads near 0 Ω between its input and its output; when the diagnosis stops, the measurements are noted so the board can be resumed or handed over.
- **Success guarantee**: the repairer has a confirmed faulty component and the cause of its failure.
- **Main success scenario**:
  1. The repairer states the symptom.
  2. The system shows the scope and the bench safety rules (guide 00) and asks whether the whole board stays within it: no built-in mains supply, nothing above 50 V DC or 25 V AC anywhere, no high-voltage marking (160 V, 250 V or 400 V capacitor), unexpected transformer or « high voltage » warning.
  3. The repairer confirms that the board is within the scope.
  4. The system gives the first move and the order of operations for that symptom (guide 03): history and external causes, photographs, inspection, rails unpowered, power-up on a current-limited supply, rails under power, reducing the zone.
  5. The repairer collects the history, rules out external causes, photographs both faces, notes the markings and inspects the discharged board.
  6. The repairer measures each rail to ground, unpowered, in both directions of the probes, and the resistance between the input and the output of each regulator, and compares with the readings the system gives (extension point « Rails unpowered »).
  7. The repairer powers the board from a current-limited bench supply and checks each rail under power, input first (extension point « Power-up »).
  8. The repairer reproduces the fault at the bench and divides the stage chain, comparing with a healthy board when one exists (extension point « Fault at the bench »).
  9. The system points to the component guide of each suspect, in their order of failure frequency (continues with UC12).
  10. The repairer confirms the faulty component and finds why it failed before replacing it.
- **Extensions**:
  - 1a. The symptom is not one the system lists: the system offers the method from its first step.
  - 3a. The board is out of scope, or the repairer does not know: the system says to stop and to hand the device to a professional; the use case ends with the minimal guarantee.
  - 5a. The markings show a high voltage (a 160 V, 250 V or 400 V capacitor, an unexpected transformer, a « high voltage » warning): continues as 3a.
  - 6a. A rail reads below 1 Ω in both directions: the repairer does not power the board normally; Find a short circuit (UC13).
  - 6b. A rail gives a doubtful low reading that no healthy board or schematic explains, the regulators reading sound between input and output (guide 92, « Avant de chercher »): the limited injection of Find a short circuit (UC13).
  - 6c. After 6a or 6b (a rail case), UC13 locates the part: the use case resumes at step 9 with it; UC13 finds no short (the rail holds its nominal voltage): the use case resumes at step 6 (measure again unpowered, regulators included, then power up); UC13 ends on a doubt, not a verdict: continues as 10a.
  - 6d. A regulator reads near 0 Ω between its input and its output, its rails not below 1 Ω to ground: the repairer does not power the board, since its output would receive its input voltage (guide 91, « Hors tension »); the regulator is the suspect; the use case resumes at step 9. When both of its rails read below 1 Ω, the measurement proves nothing: continues as 6a, then the repairer measures the regulator again.
  - 7a. The supply stays in current limit at partial voltage and nothing heats: the repairer raises the limit in steps, up to the original adapter's nominal current, and watches again.
  - 7b. The supply stays in current limit at a voltage near 0 V, or a part heats, or the limit stays reached at the adapter's nominal current: the repairer switches off at once; Find a short circuit (UC13); continues as 6c.
  - 7c. A rail is too high: the repairer switches off at once (the current limit does not protect against overvoltage); its regulator is the suspect; the use case resumes at step 9.
  - 7d. A rail is absent or low: the repairer traces it back towards its source (guide 91); the use case resumes at step 9.
  - 8a. The fault does not show at the bench: Find an intermittent fault (UC16); the use case resumes at step 9 with the part located, or continues as 10a when the fault never shows.
  - 10a. Nothing is left to divide and no component is confirmed, or a part stays « not proven » with no other suspect: the system gives the stop conditions; the repairer notes the measurements to resume later or hand the board over; the use case ends with the minimal guarantee.
  - 10b. The cause of the failure is not found: the repairer checks the parts upstream and downstream that the component guide names before replacing; an unsound one becomes the suspect (step 9).
  - 10c. The repair check fails: another fault is present; the use case resumes at step 9.
- **Extension points**: « Rails unpowered » (step 6), « Power-up » (step 7), « Fault at the bench » (step 8).
- **Relationships**: extended by UC13 at « Rails unpowered » and at « Power-up », and by UC16 at « Fault at the bench »; continues with UC12 (navigation, no «include», as between UC2 and UC3).
- **Needs and NFR**: N1, N2, N7, N8; NFR-4.
- **Realisation**: [07-activity-diagnose-board.md](../troubleshooting/07-activity-diagnose-board.md) (`ACT-diagnose-board`).
- **Today**: guide 03 holds the method, its symptom table (step 1), its decision tree and its stop conditions; the site has no entry by symptom: the menu lists the guides by component family. Entry by symptom: story #207; a menu scannable on a phone: #191.

### UC12 — Follow a component guide at the bench (content shipped for families 1 to 3; reading support planned, epic #161)

- **Level**: user goal.
- **Primary actor**: Repairer; also Learner.
- **Stakeholders and interests**: repairer — the expected reading and what it proves, safely; learner — why the meter reads as it does; author — every component guide follows the template (`troubleshooting/gabarit.md`).
- **Precondition**: the family of the suspect part is known (from UC11, UC15 or its marking).
- **Trigger**: the repairer has a suspect part in front of them.
- **Minimal guarantee**: the safety note of the guide comes before its measurements; a reading that the meter cannot prove is never presented as a verdict.
- **Success guarantee**: the repairer knows whether the part is faulty, what its failure implies elsewhere on the board and how to replace it.
- **Main success scenario**:
  1. The repairer opens the guide of the part's family (extension point « Guide open »).
  2. The system shows the summary, the safety note, how to identify the part and its failure modes ranked by frequency, each with what it implies elsewhere.
  3. The repairer inspects the part by the senses (level 1).
  4. The system gives, for each measurement, whether it holds out of circuit (level 2) or in circuit (level 3), whether it is taken unpowered (ohmmeter, beeper, diode, capacitance: board switched off, batteries removed, capacitors discharged and checked with the voltmeter) or as a voltage under power from a current-limited supply when no fault that forbids the power-up (4a) is still on the board (guides 00, 02, 03, 91), the meter mode and range, the expected reading for a healthy part and for each failure mode, and why the meter reacts so.
  5. The repairer switches off and discharges the board before any unpowered measurement or desoldering, measures and compares with the expected readings.
  6. The system gives the decision tree and the bench cheat sheet of the guide.
  7. The repairer reaches a verdict and, before replacing, checks the cause upstream and downstream.
- **Extensions**:
  - 1a. The guide is not written yet (a menu row without a link): the system says it is planned; the use case ends with the minimal guarantee.
  - 2a. The learner reads the presentation of the part first (sections 1 to 5: what it is, history, how it works, how it is made, uses, quiz); the repairer follows the link of the summary straight to troubleshooting (section 6). The use case resumes at step 2.
  - 4a. UC11 forbade the power-up (a rail below 1 Ω, 6a; a doubtful reading not shown harmless, 6b; a regulator near 0 Ω between input and output, 6d; current limit or a part heating at power-up, 7b; a rail too high, 7c): only unpowered and out-of-circuit measurements apply; a fault that only a powered measurement could show stays « not proven ».
  - 5a. The reading in circuit is ambiguous (parallel paths, conducting junctions, charging capacitors): the system explains why and when to lift a leg (guide 02); the use case resumes at step 5 out of circuit.
  - 5b. A basic meter cannot prove the fault: the system says so and names the method or the instrument that can (level 4, instrument pages i1 to i8); the verdict stays « not proven », never « good ».
  - 7a. The part is faulty: the system gives how to replace it; the repairer replaces it and checks the repair (guide 03, step 10).
- **Extension points**: « Guide open » (step 1).
- **Relationships**: extended by UC18 at « Guide open ».
- **Needs and NFR**: N3, N4, N6, N7, N8, N11; NFR-1, NFR-2, NFR-4.
- **Today**: every published component guide follows the template (levels 1 to 4, decision tree, cheat sheet, sources); its figures come from the generator (`scripts/figures`, checked by `generate.py --check`), or are illustrations drawn in the style of `joints.svg` and `indices.svg` that pass the illustration tests of `scripts/figures/test_figures.py` (`test_illustrations_are_found`, `test_illustration_is_a_safe_standalone_svg`); the guides overflow the screen on a phone and a tablet (UI review 2026-11-28, finding 1, #186).

### UC13 — Find a short circuit (content shipped: guide 92)

- **Level**: user goal.
- **Primary actor**: Repairer.
- **Stakeholders and interests**: repairer — locate the shorted part without destroying the board or getting burnt; author — injection is described only with a current-limited bench supply.
- **Precondition**: the board is within the low-voltage scope (UC11 step 3, or guide 00).
- **Trigger**: a rail reads a short, or a doubtful low resistance to ground with every regulator of the rail reading sound between its input and its output, at power-up the supply stays in current limit near 0 V, a part heats, or the limit stays reached at the adapter's nominal current (UC11 7a: a partial voltage with nothing heating first raises the limit in steps), or a fuse blows at power-on.
- **Minimal guarantee**: no step powers the board normally while the short stands; injection is given only from a current-limited bench supply, at most at the rail's nominal voltage, every other source removed.
- **Success guarantee**: the shorted part or defect is located, and the repairer knows what to check before replacing it.
- **Main success scenario**:
  1. The repairer opens the short-circuit path.
  2. The system shows how to confirm that it is really a short and the shorts that are not a component.
  3. The repairer confirms the short.
  4. The system gives the three means in order: divide the rail, inject a limited current and look for the hot spot, follow the millivolts.
  5. The repairer applies them until one part or one spot holds the fault.
  6. The system gives which part to desolder first and what to check after finding it.
- **Extensions**:
  - 3a. The low reading is a junction, a charging capacitor or a load that a healthy board or the schematic explains, not a short: the system says so; the repairer resumes UC11 at step 6 (measure again unpowered, regulators included, then power up).
  - 4a. The rail is only doubtful (a few ohms to a few hundred ohms, that no healthy board or schematic explains): the system gives the limited injection first, read as in extension 5c; nothing is lifted or desoldered until the fault is confirmed, and dividing the rail comes only after (guide 92, « Avant de chercher » and « Diviser le rail »).
  - 5a. The rail leaks rather than shorts: the system gives the leaking-rail method.
  - 5b. The short is between two rails: the system gives that case.
  - 5c. The injection reaches the rail's nominal voltage, the supply stays out of current limit and nothing heats: no hard short; the repairer notes the current, removes the injection leads, closes what was opened and resumes UC11 at step 6 (measure again unpowered, regulators included, then power up) (guide 92, « Régler et monter par paliers », point 5).
  - 5d. The ceiling of the steps is unknown and the rail is only doubtful: a current limit at 100 mA is a doubt, not a verdict; nothing is desoldered on that reading; the use case ends with the minimal guarantee (guide 03, « Quand s'arrêter »).
- **Relationships**: extends UC11 at « Rails unpowered » [a rail reads a short or a doubtful low reading] and at « Power-up » [the supply stays in current limit near 0 V or at the adapter's nominal current, or a part heats]; also started on its own by a repairer who already knows the rail is shorted.
- **Needs and NFR**: N5, N8; NFR-4.
- **Today**: guide 92, reachable from the menu (part 9) and from guide 03.

### UC14 — Look up a passage or a threshold (planned, epic #161)

- **Level**: user goal (a few seconds, probes in hand).
- **Primary actor**: Bench repairer.
- **Stakeholders and interests**: bench repairer — reach the step, the expected value or the threshold without scrolling a long page.
- **Precondition**: the repairer knows which guide holds the passage.
- **Trigger**: before, during or after a measurement, the repairer needs one step or one value.
- **Minimal guarantee**: no data is altered.
- **Success guarantee**: the passage is on screen with its section heading, at an address the repairer can keep.
- **Main success scenario**:
  1. The repairer opens the guide.
  2. The system shows its table of contents and its bench cheat sheet.
  3. The repairer picks a section.
  4. The system shows the section at a stable address.
- **Extensions**:
  - 1a. The repairer kept the address of the section: the system opens it directly.
  - 3a. The passage is in another guide: the technique index of the menu points to the guide that explains the technique.
- **Needs and NFR**: N9; NFR-2.
- **Today**: every guide ends with a bench cheat sheet and the menu has a technique index; every heading already has an anchor (Astro heading ids, used by the menu links such as `#appareils-de-mesure-et-de-test--84`), not guarded by a test; a guide has no table of contents (to design) and no previous or next link (UI review finding 5, #192).

### UC15 — Identify a part without a schematic (partly shipped: guide 90 and the « Identifier le composant » section of each guide)

- **Level**: user goal.
- **Primary actor**: Repairer.
- **Stakeholders and interests**: repairer — the reference or the value, to open the right guide and the datasheet.
- **Precondition**: none.
- **Trigger**: an unmarked, SMD-coded or unknown part, and no schematic.
- **Minimal guarantee**: a marking that cannot be resolved is reported as such, never turned into a guessed reference.
- **Success guarantee**: the repairer knows the part's family and, when the marking allows it, its reference and its datasheet.
- **Main success scenario**:
  1. The repairer photographs the part and its surroundings.
  2. The system shows how to read a marking: grazing light, abbreviated codes, date and lot codes to leave out of the search, pin 1.
  3. The repairer reads the marking.
  4. The system gives, for the family, its usual packages, marking codes and pinout.
  5. The repairer identifies the part and opens its guide (continues with UC12).
- **Extensions**:
  - 3a. The marking is erased or illegible: the system suggests comparing with an identical part on the board or on a board of the same model, and notes that a package that heated is itself a clue.
  - 5a. The family stays unknown: the repairer locates the rails and the regulators (guide 03, step 3) to narrow down the part's role; the use case ends with the minimal guarantee.
- **Needs and NFR**: N13, N11; NFR-1.
- **Today**: guide 90 explains how to photograph pins and read an IC marking; its figures come from the generator (`test_guide_90.py`) and its illustrations `joints.svg` and `indices.svg` pass the illustration tests of `scripts/figures/test_figures.py`; each component guide has its identification section; there is no entry by marking.

### UC16 — Find an intermittent fault (partly shipped: section of guide 03)

- **Level**: user goal.
- **Primary actor**: Repairer.
- **Stakeholders and interests**: repairer — make the fault show without harming the board.
- **Precondition**: the board is within the low-voltage scope.
- **Trigger**: the fault comes and goes, or does not show at the bench.
- **Minimal guarantee**: no step unplugs or plugs a connector or a ribbon cable under power.
- **Success guarantee**: the fault is provoked and located on a joint, a contact or a temperature-sensitive part, or the repairer holds a record of what moved first.
- **Main success scenario**:
  1. The repairer opens the intermittent-fault method.
  2. The system gives the unpowered checks first: continuity between each pin and its track, pressing lightly with an insulating tool.
  3. The repairer runs them.
  4. The system gives the powered checks on a current-limited supply: tap the board and the parts with an insulating, non-metallic tool, move the connectors and the cables gently without unplugging them, note the dependence on temperature, record the measurement over time.
  5. The repairer provokes the fault and locates it (continues with UC12 for the suspect part).
- **Extensions**:
  - 5a. The fault never shows: the system gives the stop conditions; the repairer notes the measurements; the use case ends with the minimal guarantee.
- **Relationships**: extends UC11 at « Fault at the bench » [the fault does not show at the bench].
- **Needs and NFR**: N14; NFR-4.
- **Today**: section « Les pannes intermittentes » of guide 03; no guide of its own and no entry by symptom.

### UC17 — Review the author's work (planned, epic #161)

- **Level**: user goal.
- **Primary actor**: Portfolio reviewer.
- **Stakeholders and interests**: reviewer — judge technical rigour, design care, development skill and teaching in a short visit; author — quality is visible, not claimed, and nothing private is published.
- **Precondition**: none.
- **Trigger**: the reviewer opens the site from a portfolio or a profile.
- **Minimal guarantee**: no data is altered; no private material (a client's board, an account identifier) is shown.
- **Success guarantee**: the reviewer has seen a representative guide or block with its sources, illustrations and safety scope, and has reached the public repository and its conception dossier.
- **Main success scenario**:
  1. The reviewer opens the site.
  2. The system presents the author, the two contents (catalogue and guides) and their quality marks: cited sources, figures from the generator and tested illustrations (NFR-1), the safety scope.
  3. The reviewer opens a representative guide or block.
  4. The system gives the way to the public repository, its licences and how the site is built and checked.
- **Extensions**:
  - 2a. The reviewer does not read French: the system says which content is in English (the block pages, the repository); the language of the frame is settled in the i18n part of #181.
- **Needs and NFR**: N12, N11; NFR-1, NFR-3.
- **Today**: `/` redirects (302) to the guides menu until the home page of #161; the frame states the licences but links neither to the repository nor to the author.

### UC18 — Print a guide (planned, epic #161; brief)

Extends UC12 at « Guide open » when the reader wants the guide on paper at the bench. The system gives a printed version without the site frame, with every figure, every table and the address of every link written out; the minimal guarantee is that nothing of the screen version is lost on paper. Needs N10; NFR-2. Today: no print stylesheet in `apps/web/src`.

## Notes

- **Actor generalization**: a third-party developer is an enthusiast who reaches the same goals
  through the API, so they inherit UC1–UC4 and UC10. The web front-end and the API are channels, not
  actors.
- **No «include» between UC2, UC4 and UC3**: moving from a list to a block is navigation, not a
  UML relationship.
- **UC6 covers variants**: declaring a variant is publishing a block with a parent, so there is
  no separate use case for it.
- **Later goals** (dashed) are named so the v1 class diagram can leave room for them; they get
  textual specifications when they are scheduled.
- **Next**: the domain class diagram (issue #2) must provide every concept named here — block,
  base circuit, parent link, typed spec, unit, difficulty, key component, source, validation
  status, hazard flag — and, for UC5, developer account and API key.
- **No per-block license in v1**: the whole catalogue is under CC BY-SA 4.0
  ([FRAMING.md](../../../FRAMING.md) § Licensing); a per-schematic license comes back only if
  third-party schematics are imported.
- **Quota per account, not per key**: rotation (UC5 extension 2a) keeps the quota attached to the
  GitHub account, so requesting a new key never bypasses it.
- **One diagram, extended (MCDA 435, #180)**: the troubleshooting and showcase domains join this
  system-level diagram rather than a new `01a` file; the file stays in `catalogue/` so that its
  links keep working.
- **Repairer is an abstract parent**: the bench repairer and the beginner repairer share every
  repair goal (UC11, UC12, UC13, UC15, UC16), so they inherit them through the triangle; only the
  bench repairer looks up a passage under time pressure (UC14, owner testimony).
- **Learner associates directly** with UC11 and UC12: the evidence for this role is weak
  (user-research.md, Method and limits), so it does not inherit the repair goals.
- **No common reader parent**: no goal is shared by every reader role, so a parent actor would
  carry no association (YAGNI).
- **Enthusiast is not related to the repairer actors**: building a circuit and repairing a board
  are different goals; one person may play both roles.
- **UC13 and UC16 extend UC11 and can also be started on their own**: a repairer who already
  knows the rail is shorted, or that the fault is intermittent, goes straight to them.
- **UC14 is a goal, not navigation**: « Look up a passage or a threshold » passes the coffee-break
  test at the bench; a table of contents is how the system serves it, not the use case.
- **Persona labels, neutral ids**: ids stay roles (`BenchRepairer`, `PortfolioReviewer`); the
  persona lives in the label only.
