# Activity diagram — troubleshooting — diagnose a board

How a repairer goes from a symptom to a confirmed faulty component with the site's guides, and which step the site serves (`ACT-diagnose-board`, realises UC11).

> **Feature**: issue #180 — front conception dossier, epic #161 (front redesign)
> **Source specs**: [guide 00](../../../../troubleshooting/00_securite/README.md) (scope and
> bench safety), [guide 03](../../../../troubleshooting/03_methode/README.md) (method, steps 1 to
> 10, intermittent faults, when to stop), [guide 92](../../../../troubleshooting/92_court_circuit/README.md)
> (short circuit), [guide 02](../../../../troubleshooting/02_pieges_en_circuit/README.md) (when to lift a
> leg), [template](../../../../troubleshooting/gabarit.md) (levels 1 to 4),
> [user-research.md](../../design/user-research.md) (needs N1, N2, N7, N8)
> **Related ADRs**: none (content method, no technical decision)
> **Realises**: UC11 · **See also**: [01-use-case.md](../catalogue/01-use-case.md) (UC11, UC12,
> UC13, UC16), [03-component-web.md](../front/03-component-web.md),
> [traceability-matrix.md](../../traceability-matrix.md)

## Context

The guides already hold this method in prose and in a decision tree (guide 03). This diagram draws it with two partitions, so the redesign of epic #161 can see which actions are the repairer's at the bench and which the site must serve: the scope check on arrival, the entry by symptom, the link from a suspect to its guide. It does not cover how a page is built or served (component and deployment diagrams) nor the content of each component guide (UC12 text).

## Diagram

```mermaid
---
title: act — UC11 Start a diagnosis from a symptom (main activity)
---
flowchart TD
  Start(["start"]) --> R1
  subgraph Repairer ["Repairer"]
    R1["State the symptom"]
    R2["Confirm that the board is within the scope"]
    R3["Collect the history and rule out external causes"]
    R4["Photograph both faces, note the markings, inspect the discharged board"]
    R5["Measure each rail to ground both ways, and each regulator input to output, unpowered"]
    R5d["Discharge again"]
    R5n["Do not power the board normally"]
    RReg["Do not power: the regulator is the suspect (guide 91, « Hors tension »)"]
    R6["Power up from a current-limited bench supply: nominal voltage, low limit, polarity checked"]
    R6r["Raise the limit in steps, up to the original adapter's nominal current"]
    RX1["Switch off at once"]
    R6c["Check each rail under power, input first"]
    RX2["Switch off at once: its regulator is the suspect"]
    RT["Trace the faulty rail back towards its source (guide 91)"]
    R7["Try to reproduce the fault at the bench"]
    R7d["Divide the stage chain, compare with a healthy board (guide 93)"]
    R8["Confirm the suspect component ⋔"]
    RN["Note the measurements, keep the part as a suspect"]
    RU["Check the parts upstream and downstream that the guide names"]
    R9["Replace, then check the repair (guide 03, step 10)"]
    R10["Note the measurements and stop"]
    UC13A["Find a short circuit ⋔ (UC13)"]
    UC16A["Find an intermittent fault ⋔ (UC16)"]
  end
  subgraph Site ["Site (apps/web)"]
    S1["Show the scope and the bench safety rules (guide 00)"]
    S2["Give the first move and the order of operations (guide 03)"]
    S3["Say to stop: out of scope, even unplugged; hand the device to a professional"]
    S4["Point to the guide of each suspect, by failure frequency"]
    S5["Give the stop conditions"]
  end
  R1 --> S1 --> R2
  R2 --> D0{"built-in mains supply, over 50 V DC or 25 V AC anywhere, or a high-voltage marking?"}
  D0 -->|"[yes or unknown]"| S3 --> End0(["end"])
  D0 -->|"[no]"| S2 --> R3 --> R4
  R4 --> D0b{"high-voltage marking, unexpected transformer or « high voltage » warning?"}
  D0b -->|"[yes]"| S3
  D0b -->|"[no]"| R5
  R5 --> D1{"unpowered reading?"}
  D1 -->|"[negative or falling, probes not swapped]"| R5d --> R5
  D1 -->|"[a rail below 1 Ω both ways]"| R5n --> UC13A
  D1 -->|"[a regulator near 0 Ω input to output, its rails not below 1 Ω]"| RReg --> M1
  D1 -->|"[a doubtful low reading that no healthy board or schematic explains, regulators sound input to output]"| UC13A
  D1 -->|"[else: kΩ or more, rising, or a low reading a healthy board or schematic explains]"| R6
  R6 --> D2{"supply in current limit, or a part heats?"}
  D2 -->|"[near 0 V, or a part heats]"| RX1
  D2 -->|"[partial voltage, nothing heats, limit below the adapter's nominal current]"| R6r --> D2
  D2 -->|"[still in current limit at the adapter's nominal current]"| RX1
  D2 -->|"[no]"| R6c
  RX1 --> UC13A
  R6c --> D3{"rails under power?"}
  D3 -->|"[a rail too high]"| RX2 --> M1
  D3 -->|"[a rail absent or low]"| RT --> M1
  D3 -->|"[rails correct]"| R7
  R7 --> D4{"fault shows at the bench?"}
  D4 -->|"[no]"| UC16A
  D4 -->|"[yes]"| R7d --> M1
  UC13A -->|"[part located]"| M1
  UC13A -->|"[no short: the rail holds its nominal voltage]"| R5
  UC13A -->|"[doubt, not a verdict]"| S5
  UC16A -->|"[fault located]"| M1
  UC16A -->|"[the fault never shows]"| S5
  M1{"merge"} --> D5{"an untested suspect is left?"}
  D5 -->|"[yes]"| S4 --> R8
  D5 -->|"[else: none, or only « not proven » parts]"| S5 --> R10 --> End1(["end"])
  R8 --> D6{"verdict?"}
  D6 -->|"[faulty]"| D7{"cause of the failure found?"}
  D6 -->|"[not faulty: next suspect]"| M1
  D6 -->|"[not proven]"| RN --> M1
  D7 -->|"[yes]"| R9
  D7 -->|"[no]"| RU --> D8{"upstream and downstream sound?"}
  D8 -->|"[no: that part is the suspect]"| M1
  D8 -->|"[yes: wear or a past cause]"| R9
  R9 --> D9{"repair check passes?"}
  D9 -->|"[yes]"| End2(["end"])
  D9 -->|"[no: another fault]"| M1
```

The call behaviour action « Confirm the suspect component » follows the levels of every component guide (template): senses first, then the meter in circuit, out of circuit when the reading in circuit is ambiguous, then an instrument when a basic meter cannot prove the fault. It returns its verdict as an output parameter, which the decision « verdict? » of the main activity tests.

```mermaid
---
title: act — Confirm the suspect component (sub-activity of ACT-diagnose-board)
---
flowchart TD
  Start(["start"]) --> S1
  subgraph Repairer ["Repairer"]
    R1["Inspect the part by the senses (level 1)"]
    RP["Switch off, remove the batteries, discharge the capacitors and check them with the voltmeter (guides 00, 02); unpowered and out-of-circuit methods only"]
    R2["Measure the part in circuit (level 3)"]
    RP2["Switch off, remove the batteries, discharge the capacitors and check them with the voltmeter"]
    R3["Lift a leg and measure out of circuit (level 2)"]
    RPow["Power up through the current-limited supply only"]
    R4["Measure with the named instrument (level 4)"]
  end
  subgraph Site ["Site (apps/web)"]
    S1["Show the safety note, the failure modes and the levels of the guide"]
    S2["Give the meter mode, range and the expected readings"]
    S3["Explain why the reading is ambiguous and when to lift a leg (guide 02)"]
    S4["Say what a basic meter cannot prove and name the instrument (pages i1 to i8, i1 and i2 published)"]
  end
  S1 --> R1 --> D1{"visible damage?"}
  D1 -->|"[yes: burnt, swollen, cracked]"| Faulty["verdict = faulty"]
  D1 -->|"[else]"| S2 --> Dm{"measurement the guide gives?"}
  Dm -->|"[voltage under power, current-limited supply, and no fault that forbids power-up is still on the board: no rail below 1 Ω, no regulator near 0 Ω input to output, no current limit or part heating at power-up, no rail found too high, every doubtful reading shown harmless]"| RPow2["Power up through the current-limited supply only"] --> R2
  Dm -->|"[else]"| RP --> R2
  R2 --> D2{"reading in circuit?"}
  D2 -->|"[matches a failure mode]"| Faulty
  D2 -->|"[ambiguous: parallel paths or junctions]"| S3 --> RP2 --> R3 --> D3{"reading out of circuit?"}
  D2 -->|"[matches a healthy part]"| Good["verdict = not faulty"]
  D3 -->|"[matches a failure mode]"| Faulty
  D3 -->|"[matches a healthy part]"| Good
  D3 -->|"[a basic meter cannot prove it]"| S4 --> Di{"instrument use?"}
  Di -->|"[unpowered]"| R4
  Di -->|"[under power, and no fault that forbids power-up is still on the board: no rail below 1 Ω, no regulator near 0 Ω input to output, no current limit or part heating at power-up, no rail found too high, every doubtful reading shown harmless]"| RPow --> R4
  Di -->|"[else: needs power the flow forbids]"| NotProven
  R4 --> D4{"instrument available and conclusive?"}
  D4 -->|"[yes, faulty]"| Faulty
  D4 -->|"[yes, healthy]"| Good
  D4 -->|"[else]"| NotProven["verdict = not proven"]
  Faulty --> Out[/"«output parameter» verdict"/]
  Good --> Out
  NotProven --> Out
  Out --> End(["end"])
```

## Notes

- **Two partitions only**: the repairer acts on the board, the site gives the content. The site never measures and holds no state about a diagnosis (no account, no storage), so every site action is « show » or « give ».
- **Scope first**: the scope check is the first decision and its « yes or unknown » branch ends the activity (guide 00 tree). A board whose mains supply is built in is out of scope even unplugged: its filter capacitor can hold several hundred volts (guide 03, « Sécurité »). A high-voltage marking (160 V, 250 V, 400 V capacitor), an unexpected transformer or a « high voltage » warning also stops the activity; it is often seen only when the markings are noted (guide 03, step 3), hence the second check after R4. Both realise the minimal guarantee of UC11 and NFR-4.
- **No short found is not a power-up**: when UC13 finds no short, the repairer measures again unpowered, regulators included (guide 91, « Hors tension », point 6: a regulator test proves nothing while both of its rails read below 1 Ω), and the decision on the unpowered readings is taken again.
- **Unpowered rails follow guide 03, step 5**: a rail below 1 Ω both ways is never powered normally and goes to the short-circuit search; a regulator near 0 Ω between its input and its output is never powered either (its output would receive its input voltage) and becomes the suspect itself, so it can never reach the power-up through the short-circuit search; a doubtful low reading that no healthy board or schematic explains goes to the limited injection of guide 92, once the regulators read sound input to output; kΩ or more, or a rising reading, goes to the power-up. A regulator test proves nothing when both of its rails read below 1 Ω to ground: the short to ground comes first (guide 03, step 5, point 3).
- **Power-up follows guide 03, step 6**: at partial voltage with nothing heating, the limit is raised in steps up to the original adapter's nominal current first; near 0 V, a part that heats, or a supply still in current limit at that current: switch off, then the short-circuit search. A rail too high under power is switched off at once (the current limit does not protect against overvoltage, guide 03, step 7).
- **Bench order of the levels**: the guides number the levels 1 to 4 (senses, out of circuit, in circuit, instruments) as an order of explanation. At the bench a soldered part is measured in circuit first (level 3); an ambiguous reading is settled by lifting a leg (level 2, guide 02 and guide 03 step 9). The sub-activity draws that bench order; the level numbers keep the guides' labels.
- **Unpowered before the meter** (guide 02, « Sécurité »): ohmmeter, beeper, diode and capacitance readings, and lifting a leg, happen with the board switched off, batteries removed, capacitors discharged and checked with the voltmeter; only voltage readings, and an instrument that needs power (oscilloscope on a rail, guide 03 step 7, page i2), are taken under power, from the current-limited supply, and only when no fault that forbids the power-up is still on the board (UC12 4a: a rail below 1 Ω, a doubtful reading not shown harmless, a regulator near 0 Ω input to output, current limit or a part heating at power-up, a rail too high; guide 91, « Première mise sous tension »). Otherwise the part is judged with unpowered and out-of-circuit methods only, or stays « not proven ».
- **« Not proven » is not « good »**: the sub-activity returns one of three verdicts, so a basic meter never clears a part it cannot test (capacitors first, need N4). A part « not proven » stays a suspect with its measurements noted; the repairer moves to the next untested suspect, or, when only « not proven » parts remain, reaches the stop conditions (guide 03, « Quand s'arrêter »: an instrument or an information one does not have).
- **UC13 and UC16 are call behaviour actions** (⋔): their own steps live in their use case text and in guides 92 and 03. UC13 returns with a located part, with no short (the rail holds its nominal voltage: power-up, guide 92 « Régler et monter par paliers » point 5, then guide 03 step 6), or with a doubt that is not a verdict (stop conditions); UC16 returns with a located fault or with none.
- **Cause before replacement** (need N7): replacement happens only after the cause is found, or after the parts upstream and downstream read sound (wear or a past cause, guide 03 tree); an unsound upstream or downstream part becomes the suspect. A repair check that fails sends the repairer back to the merge: a fault can hide another (guide 03, « Les règles de la méthode »).
- **What the redesign must add** (Site partition): an entry by symptom (S2 today needs the reader to open guide 03 and find its table; story #207) and a link from each suspect to its guide inside the flow (S4).
- **Not drawn**: the 30-odd component guides one by one, the visible clue of guide 03 step 4 that names a zone before the rails are measured, and the wait between sittings (a repair over several days resumes at the merge with the noted measurements).
