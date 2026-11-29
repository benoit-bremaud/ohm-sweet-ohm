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
> UC13, UC16), [03-component-web.md](03-component-web.md),
> [traceability-matrix.md](../../traceability-matrix.md)

## Context

The guides already hold this method in prose and in a decision tree (guide 03). This diagram draws it with two partitions, so the redesign of epic #161 can see which actions are the repairer's at the bench and which the site must serve: the scope check on arrival, the entry by symptom, the link from a suspect to its guide. It does not cover how a page is built or served (component and deployment diagrams) nor the content of each component guide (UC12 text).

## Diagram

```mermaid
---
title: act — UC11 Diagnose a board (main activity)
---
flowchart TD
  Start(["start"]) --> R1
  subgraph Repairer ["Repairer"]
    R1["State the symptom"]
    R2["Confirm that the board is within the scope"]
    R3["Collect the history and rule out external causes"]
    R4["Photograph both faces and inspect the discharged board"]
    R5["Measure each rail to ground, unpowered"]
    R6["Power up on a current-limited supply and check each rail"]
    R7["Reproduce the fault and divide the stage chain"]
    R8["Confirm the suspect component ⋔"]
    R9["Find why it failed, then replace and check the repair"]
    R10["Note the measurements and stop"]
    UC13A["Find a short circuit ⋔ (UC13)"]
    UC16A["Find an intermittent fault ⋔ (UC16)"]
  end
  subgraph Site ["Site (apps/web)"]
    S1["Show the scope and the bench safety rules (guide 00)"]
    S2["Give the first move and the order of operations (guide 03)"]
    S3["Say to stop and hand the device to a professional"]
    S4["Point to the guide of each suspect, by failure frequency"]
    S5["Give the stop conditions"]
  end
  R1 --> S1 --> R2
  R2 --> D0{"within 50 V DC / 25 V AC everywhere?"}
  D0 -->|"[no or unknown]"| S3 --> End0(["end"])
  D0 -->|"[yes]"| S2 --> R3 --> R4 --> R5
  R5 --> D1{"rail reads a short?"}
  D1 -->|"[yes]"| UC13A
  D1 -->|"[else]"| R6
  R6 --> D2{"rails under power?"}
  D2 -->|"[current limit or a part heats]"| UC13A
  D2 -->|"[a rail too high: switch off]"| M1
  D2 -->|"[a rail absent or low: trace it back, guide 91]"| M1
  D2 -->|"[rails correct]"| R7
  R7 --> D3{"fault shows at the bench?"}
  D3 -->|"[no]"| UC16A
  D3 -->|"[yes]"| M1
  UC13A --> M1
  UC16A --> M1
  M1{"merge"} --> D4{"a suspect is left?"}
  D4 -->|"[yes]"| S4 --> R8
  D4 -->|"[else]"| S5 --> R10 --> End1(["end"])
  R8 --> D5{"component faulty?"}
  D5 -->|"[yes]"| R9 --> End2(["end"])
  D5 -->|"[else: next suspect]"| M1
```

The call behaviour action « Confirm the suspect component » follows the levels of every component guide (template): senses first, then the meter in circuit, out of circuit when the reading in circuit is ambiguous, then an instrument when a basic meter cannot prove the fault.

```mermaid
---
title: act — Confirm the suspect component (sub-activity of ACT-diagnose-board)
---
flowchart TD
  Start(["start"]) --> S1
  subgraph Repairer ["Repairer"]
    R1["Inspect the part by the senses (level 1)"]
    R2["Measure the part in circuit (level 3)"]
    R3["Lift a leg and measure out of circuit (level 2)"]
    R4["Measure with the named instrument (level 4)"]
  end
  subgraph Site ["Site (apps/web)"]
    S1["Show the safety note, the failure modes and the levels of the guide"]
    S2["Give the meter mode, range and the expected readings"]
    S3["Explain why the reading is ambiguous and when to lift a leg (guide 02)"]
    S4["Say what a basic meter cannot prove and name the instrument (pages i1 to i8, i1 and i2 published)"]
  end
  S1 --> R1 --> D1{"visible damage?"}
  D1 -->|"[yes: burnt, swollen, cracked]"| Faulty(["end: faulty"])
  D1 -->|"[else]"| S2 --> R2 --> D2{"reading in circuit?"}
  D2 -->|"[matches a failure mode]"| Faulty
  D2 -->|"[ambiguous: parallel paths or junctions]"| S3 --> R3 --> D3{"reading out of circuit?"}
  D2 -->|"[matches a healthy part]"| Good(["end: not faulty"])
  D3 -->|"[matches a failure mode]"| Faulty
  D3 -->|"[matches a healthy part]"| Good
  D3 -->|"[a basic meter cannot prove it]"| S4 --> R4 --> D4{"instrument available and conclusive?"}
  D4 -->|"[yes, faulty]"| Faulty
  D4 -->|"[yes, healthy]"| Good
  D4 -->|"[else]"| NotProven(["end: not proven"])
```

## Notes

- **Two partitions only**: the repairer acts on the board, the site gives the content. The site never measures and holds no state about a diagnosis (no account, no storage), so every site action is « show » or « give ».
- **Scope first**: the scope check is the first decision and its « no or unknown » branch ends the activity (guide 00); it realises the minimal guarantee of UC11 and NFR-4.
- **Bench order of the levels**: the guides number the levels 1 to 4 (senses, out of circuit, in circuit, instruments) as an order of explanation. At the bench a soldered part is measured in circuit first (level 3); an ambiguous reading is settled by lifting a leg (level 2, guide 02 and guide 03 step 9). The sub-activity draws that bench order; the level numbers keep the guides' labels.
- **« Not proven » is not « good »**: the sub-activity has three outcomes, so a basic meter never clears a part it cannot test (capacitors first, need N4).
- **UC13 and UC16 are call behaviour actions** (⋔): their own steps live in their use case text and in guides 92 and 03; they return to the merge with a suspect, or with none.
- **Cause before replacement** (need N7): replacement happens only after the cause is found (R9); a part found faulty never ends the activity without that step.
- **What the redesign must add** (Site partition): an entry by symptom (S2 today needs the reader to open guide 03 and find its table, #191) and a link from each suspect to its guide inside the flow (S4).
- **Not drawn**: the 30-odd component guides one by one, and the wait between sittings (a repair over several days resumes at the merge with the noted measurements).
