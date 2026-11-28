# User research and personas

Who reads Ohm Sweet Ohm, what they try to do and where they get stuck, from the owner's testimony and online forums (2026-11-29, issue #179, epic #161); the candidate needs feed the use cases of #180.

## Method and limits

- **Owner testimony**: four-question questionnaire on bench use, 2026-11-29.
- **Online research** (`customer-research`, online mode): 19 forum pages opened on 2026-11-29, 18 usable; only opened pages are cited.
- **Not covered**: Reddit (every fetch refused), forum.hardware.fr and electronique-pratique (nothing usable found), element14 (timeout).
- **Sample bias**: small, mostly French (Futura-Sciences 2012-2024), only 2 threads from the last 12 months; posters are people who got stuck. 6 of 18 threads are about mains or switch-mode boards, outside the site's low-voltage scope, but their pains transfer.
- **Confidence**: medium at best; no theme is confirmed by enough independent sources for the site's exact audience.
- **No evidence** for students, technicians or recruiters in the forum sample: their personas rest on the owner's statements only.

## Owner testimony

| Question | Answer | Consequence |
| --- | --- | --- |
| Device at the bench | phone, computer, tablet and paper, all four | every width works; a print stylesheet is needed |
| When the guide is opened | before, during the measurement, when stuck, after to check a value, all four | a guide must work for a full read and for a targeted jump: table of contents, anchors, cheat sheet |
| What bothers most today | finding a passage, reading on a phone, layout, finding the right guide, all four | matches the audit of 2026-11-28 (#191, #192, #186, #194) |
| What a recruiter must feel | technical rigour, design care, development skill, teaching, all four | the site is also a portfolio piece; quality is visible, not claimed |

## What forum posters say

Pains, ranked by the number of threads where they appear (out of 18):

| # | Pain | Threads |
| --- | --- | --- |
| P1 | No method: a dead board and no idea where to start | 11 |
| P2 | Reading a part in circuit: desolder or not, readings that look wrong | 7 |
| P3 | No schematic, part not identified (SMD codes, unmarked parts) | 7 |
| P4 | Capacitor: cannot tell good from bad with a basic meter | 6 |
| P5 | Finding a short: low ohms everywhere, nothing heats | 5 |
| P6 | Which meter mode or range for which part | 5 |
| P7 | Replacing parts without finding the cause | 4 |
| P8 | Safety fear, rare but intense (one poster gave up and bought a new device) | 3 |
| P9 | Intermittent fault (dry joint, cracked track) | 3 |

- **Triggers**: a cheap or sentimental object dies, visible damage (swollen capacitor, burnt smell), a fuse that blows at power-on, the wish to learn rather than rebuy.
- **Desired outcomes**: a first move and an order of operations (one poster asks for a flowchart), which parts to test with the expected reading, a verdict (repair or give up), safe measurements.
- **Photos**: helpers ask for photos of both faces of the board in 5 threads; posters photograph their boards.
- **Words to use in French**: panne, carte, condensateur (« condo » when informal), HS, CMS, bip, court-circuit franc, soudure sèche, dessouder, tension, masse, schéma.

## Sources

| ID | Thread | URL |
| --- | --- | --- |
| F1 | Futura-Sciences, find the fault on a toy board (2015) | <https://forums.futura-sciences.com/electronique/701996-trouver-panne-identifier-probleme-un-circuit-imprime.html> |
| F2 | Futura-Sciences, short on a CD radio board (2020) | <https://forums.futura-sciences.com/depannage/894223-diagnostic-court-circuit-carte-electronique.html> |
| F3 | Futura-Sciences, short on a mixer, SMD inductor (2022) | <https://forums.futura-sciences.com/depannage/923311-question-concernant-recherche-dun-court-circuit.html> |
| F4 | Futura-Sciences, X2 capacitor test with a multimeter (2015) | <https://forums.futura-sciences.com/electronique/716301-test-condensateur-classe-x2-multimetre.html> |
| F5 | Futura-Sciences, faulty part in a small speaker, novice (2022) | <https://forums.futura-sciences.com/bricolage-decoration/922671-detection-composant-panne.html> |
| F6 | Futura-Sciences, LG monitor board, swollen capacitors (2016) | <https://forums.futura-sciences.com/depannage/758970-carte-decran-lg.html> |
| F7 | Futura-Sciences, home trainer board, cracked resistor (2019-2025) | <https://forums.futura-sciences.com/depannage/847389-depannage-circuit-imprime-home-trainer.html> |
| F8 | Futura-Sciences, TV supply board dead short (2024) | <https://forums.futura-sciences.com/depannage/953650-carte-alimentation-tv-court-circuit-franc.html> |
| F9 | Futura-Sciences, techniques to make a device work (2012) | <https://forums.futura-sciences.com/electronique/561897-techniques-faire-marcher-un-appareil-electronique.html> |
| F10 | Futura-Sciences, electric fence board (2017) | <https://forums.futura-sciences.com/depannage/800221-me-dire-panne-resolu.html> |
| E1 | EEVblog, how to find a short (2016) | <https://www.eevblog.com/forum/beginners/how-to-find-short/msg1061825> |
| E2 | EEVblog, multimeter use for beginners (2018) | <https://eevblog.com/forum/beginners/dmm-useage-for-us-real-beginners-a-hkj-5-min-block-of-instruction> |
| A1 | All About Circuits, where to start on a motor control board (2026) | <https://forum.allaboutcircuits.com/threads/where-to-start-check-on-motor-control-board-troubleshooting.210562/> |
| A2 | All About Circuits, what to check first when a circuit stops (2026) | <https://forum.allaboutcircuits.com/threads/what-do-you-check-first-when-a-circuit-stops-working.211334/> |
| P1s | PedalPCB, pedal troubleshooting, where to start (2023) | <https://forum.pedalpcb.com/threads/kliche-troubleshooting-where-to-start.18590/> |
| I1 | iFixit Answers, test bad capacitors on a logic board (2016) | <https://ts.ifixit.com/Answers/View/342802/How+to+test+bad+capacitors+on+logic+board> |
| I2 | iFixit Answers, beginner tips (2017) | <https://ts.ifixit.com/Answers/View/373453/Beginners+tips+-help+please> |
| I3 | iFixit Answers, multimeter to troubleshoot parts (2011) | <https://meta.ifixit.com/Answers/View/1804/Using+a+multimeter+to+troubleshoot+parts> |
| I4 | iFixit Answers, test a power supply with a multimeter (2019) | <https://www.ifixit.com/Answers/View/587787/How+to+test+power+supply+using+a+multimeter> |

## Personas

Actor names are the ones the use case diagram of #180 will use.

### Bench technician (the owner)

- **Context**: repairs low-voltage boards at the bench, probes in hand; reads on phone, computer, tablet or paper, before, during and after the measurement.
- **Job**: when a board fails, find the faulty part and its cause quickly and safely, then check a threshold.
- **Pains**: long guides without a table of contents, phone reading, finding the right guide.
- **Success**: reaches the right step in a few seconds; the value or threshold is where expected.

### Beginner

- **Context**: a hobbyist with a basic multimeter and a dead object (toy, speaker, pedal); patient, works over days; photographs the board; afraid of damaging it or getting hurt.
- **Job**: when an object dies, know where to start and which part to test, to repair instead of rebuying.
- **Pains**: P1, P2, P4, P6, P8.
- **Success**: a first move, an order of operations, the reading to expect, and a clear verdict.

### Student or technician

- **Context**: learns or practises the method (course, workshop, first job); reads on a computer.
- **Job**: understand why a component reads as it does and apply a repeatable method.
- **Evidence**: owner's statement only; repair-shop learners appear in I1 and I2.
- **Success**: the explanation behind each measurement, sources to go further.

### Recruiter

- **Context**: opens the site from a portfolio or a profile, a few minutes, often on a computer.
- **Job**: judge the author's technical rigour, design care, development skill and teaching ability.
- **Evidence**: owner's statement only.
- **Success**: sees quality at once (identity, illustrations, sources, safety) and finds the code and the method behind it.

## Candidate needs for the use cases (#180)

Candidates, not decisions; each one cites its evidence.

| # | Need | Persona | Evidence |
| --- | --- | --- | --- |
| N1 | A « start here » entry that gives the first move and the order of operations | beginner | P1, A1 |
| N2 | Enter by symptom (dead, short, hot part, no voltage) as well as by component family | beginner, bench technician | triggers, P1 |
| N3 | At each measurement, say in circuit or out of circuit and what a reading means in parallel | beginner, student | P2 |
| N4 | Say plainly what a basic meter can and cannot prove (capacitors first) | beginner | P4, F4, I1 |
| N5 | A short-circuit path of its own | bench technician, beginner | P5, E1 |
| N6 | The meter mode and range next to each step | beginner | P6 |
| N7 | Find the cause before replacing, repeated in every guide | all | P7 |
| N8 | Safety scope visible on arrival, calm tone, what is out of scope (mains) | beginner | P8, scope drift |
| N9 | Jump to a passage: table of contents, anchors, cheat sheet | bench technician | owner testimony, #192 |
| N10 | Read comfortably on any device and on paper | bench technician | owner testimony, #186, #194 |
| N11 | Annotated photos and illustrations that read on a small screen, in the style of the existing figures | beginner, recruiter | photo requests in 5 threads, owner rule on #181 |
| N12 | Show the method and the code behind the site (sources, tests, repository) | recruiter | owner testimony |

## Open questions

- Reddit not covered: rerun through a browser session if the owner wants it.
- Real device mix of visitors: no analytics read yet.
- Students, technicians and recruiters: no outside evidence.
