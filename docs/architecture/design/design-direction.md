# Design direction, motion and language

The design direction of the Ohm Sweet Ohm redesign (issue #181, epic #161): four directions drawn as Penpot mood boards, the owner's choice of D with French first, the motion rules, the language strategy and the build bricks #218 to #224.

## Inputs

- **Audit**: [2026-11-28 UI review](../qa/2026-11-28-ui-review-site.md), 27/45; about 40 % of the sheet empty at 1440 px on guides, guides wider than the screen at 390 and 768 px.
- **Users**: [user research](user-research.md), needs N1 to N14; every device and paper (NFR-2).
- **Use cases**: UC11 to UC18 in [catalogue/01-use-case.md](../diagrams/catalogue/01-use-case.md); full width is NFR-3 in the [traceability matrix](../traceability-matrix.md).
- **Owner rules (2026-11-28)**: the layout uses the full page width; illustrations keep the style of `scripts/figures/elements.py` and of guide 90 (`joints.svg`, `indices.svg`), refined, never replaced.
- **Current tokens**: `apps/web/src/styles/global.css` (drawing-sheet world of PR #32: IBM Plex Sans and Mono, copper accent, dot grid).
- **Added after the first boards** (2026-11-30 to 2026-12-02):
  - the two-part guide template of [`troubleshooting/gabarit.md`](../../../troubleshooting/gabarit.md) (#229): presentation in sections 1 to 5 with one anecdote and one analogy in `<aside>` boxes, « Pour aller plus loin » folds and a quiz, then « 6 Dépanner »;
  - the drawing standards of the figures (owner, 2026-12-02): IEC 60617 symbols, current as a blue arrowhead on the wire, voltage as an amber arrow beside the part, tip toward +; the dashed animated `.flow` lines are dropped (`i_arrow`, `u_arrow` in `elements.py`);
  - the mascot « Ohm », a small Omega (owner, 2026-12-01, #230).

## Frame

| Surface | Mode | Why |
| --- | --- | --- |
| Guide (`/depannage/<guide>`) | Read, secondary Operate | the presentation (sections 1 to 5, quiz) is read in full by the learner (UC12, extension 2a); « 6 Dépanner » is jumped into at the bench, probes in hand (N9) |
| Guide menu (`/depannage/`) | Operate | scanned to find the right guide by symptom or family (N2) |
| Block page (`/blocks/<slug>`) | Read | a schematic and its specifications |
| Home (new, replaces the `302`) | Experience, secondary Read | the work leads; the site is also the author's portfolio piece (N12) |

- **Invention level**: new world (explicit redesign, owner 2026-11-20); the drawing-sheet look is evidence, not something to polish. The illustration style is the one pinned constraint.
- **Idea**: on this site, the multimeter reading becomes the device: every step shows the meter mode, the range and the expected reading in one « reading strip », the same strip the illustrations already draw on the meter's display (N3, N6). A generic electronics blog cannot reuse it: it comes from the bench measurement.
- **Boldness**: spent on the reading strip only; everything around it stays quiet.

## Full-width layout (all directions)

At 1440 px, the sheet uses the full width in three columns; the text keeps its 65-character measure, the width goes to navigation and to bench aids instead of empty margin.

```text
1440 px
+----------------------------------------------------------------------------------+
| wordmark      Guides  Catalogue  À propos                              FR | EN   |
+----------------+----------------------------------------+------------------------+
| GUIDES (nav)   | Guide title                            | ON THIS PAGE (toc)     |
| 00 Méthode     | lead                                   |  En bref               |
| 02 En circuit  | [ SAFETY: scope 50 V DC / 25 V AC ]    |  1-5 Présentation, quiz|
| 10 Résistance  |                                        |  6 Dépanner            |
| 11 Condensat.  | Step text, 65ch measure                | ---------------------- |
| ...            | [ READING STRIP: Ω · 200 Ω · ≈ R ]     | BENCH CHEAT SHEET      |
|                | +------------------------------------+ |  thresholds, sticky    |
|  240 px        | | figure, may span text + right rail | |  320 px                |
|                | +------------------------------------+ |                        |
+----------------+----------------------------------------+------------------------+

390 px
+------------------------------+
| wordmark            ☰  FR|EN |
+------------------------------+
| Guide title                  |
| [ SAFETY ]                   |
| [ On this page  v ]  (fold)  |
| Step text                    |
| [ READING STRIP ]            |
| figure, full bleed           |
| [ Cheat sheet  v ]  (fold)   |
| ‹ previous     next ›        |
+------------------------------+
```

- **768 px**: two columns (text and toc); the guide nav moves to the menu button.
- **Figures** may span the text column and the right rail at 1440 px (wide decision trees, finding 7 of the audit; landscape measurement figures by analogy).
- **Print**: one column, no nav, cheat sheet at the end (NFR-2); folds print open, quiz answers included (a closed `<details>` does not render its content: a `beforeprint` script opens them, or `::details-content` where supported; to prove in #221).
- **Cheat sheet**: the right rail carries the guide's « Aide-mémoire d'établi » section, so the bench thresholds stay in view while « 6 Dépanner » scrolls.

## Guide components (two-part template)

| Component | Source | Look in D |
| --- | --- | --- |
| Safety box | `>` quotation, reserved to safety | `--hazard` on `--hazard-bg`, `--rule-strong` (2 px) on the inline start, the mascot's warning pose at its head |
| Anecdote, analogy | `<aside>`, once each per guide | `--accent-tint` ground, `--rule-strong` (2 px) `--accent` rule on the inline start (replaces the copper box; the accent stays a rule and a pale tint, never text other than links), the mascot's explaining pose at its head |
| « Pour aller plus loin » | `<details>` folded by default | `--rule` border, `--ink-muted` summary with a chevron; one look for every fold (tree text, toc and cheat sheet on phone) |
| Quiz | `<details>`, one answer fold per question inside it | the question fold looks like any fold, the mascot's explaining pose at its head; the answers fold without a second frame |
| Reading strip | step of « 6 Dépanner » with a measurement | `--lcd` ground, `--lcd-ink` in IBM Plex Mono, `--meter` frame (decorative: the text carries the reading, so the frame needs no 3:1) |

The boxes stay apart by shape and colour, never by colour alone: hazard red with the warning pose, the anecdote and analogy box in accent tint, the quiz as a fold, the LCD strip in mono type.

## Directions

Each direction is shown in Penpot (file `oso-system`, page « Mood boards ») on the same guide sample at 390 and 1440 px: guide header, safety box, reading strip, a table, and an illustration with the multimeter selector highlighted. The illustrations keep their style in every direction; only their frame and the page around them change.

Contrast measured on the hex values (WCAG relative luminance); every text pair is at least 4.5:1.

### A. Bench sheet (sober technical)

- **Feel**: a calibrated instrument sheet; cool greys, one signal blue.
- **Colour (light / dark)**:

  | Role | Light | Dark | Text contrast on sheet |
  | --- | --- | --- | --- |
  | Ground | `#f7f8fa` | `#0d1117` | |
  | Sheet | `#ffffff` | `#161b22` | |
  | Ink | `#1f2933` | `#e6edf3` | 14.8 / 14.6 |
  | Muted ink | `#5f6b7a` | `#9aa7b4` | 5.4 / 7.1 |
  | Accent (links, active) | `#1d4ed8` | `#60a5fa` | 6.7 / 6.8 |
  | Hazard on hazard ground | `#b91c1c` on `#fdecec` | `#f87171` on `#2d1517` | 5.7 / 6.2 |

- **Type**: IBM Plex Sans (text), IBM Plex Mono (readings, values).
- **Relation to illustrations**: the chrome uses the figure palette itself (ink `#1f2933`, muted `#5f6b7a`, rule `#d5dbe3`, the dark set of `elements.py`): figures and page are one system.
- **Risk**: sober can read as cold for the beginner repairer (P8, safety fear).

### B. Workshop (warm)

- **Feel**: a well-kept workshop notebook; warm paper, copper, a serif for titles.
- **Colour**:

  | Role | Light | Dark | Text contrast on sheet |
  | --- | --- | --- | --- |
  | Ground | `#f5efe4` | `#17120e` | |
  | Sheet | `#fffaf2` | `#211a14` | |
  | Ink | `#2a211a` | `#f1e8dc` | 15.2 / 14.2 |
  | Muted ink | `#6b5d50` | `#bfae9b` | 6.1 / 8.0 |
  | Accent (copper) | `#9a4f16` | `#e09a5f` | 5.8 / 7.3 |
  | Hazard on hazard ground | `#9f1d1d` on `#fbe6e1` | `#ff9b8a` on `#3a1a14` | 6.6 / 7.7 |

- **Type**: Source Serif 4 (titles), IBM Plex Sans (text), IBM Plex Mono (readings).
- **Relation to illustrations**: the cool figure panels sit on a white mat inside warm paper; the contrast between the two must be checked on the boards.
- **Risk**: two families and a warm ground move away from the figures' cool palette.

### C. Instrument panel (retro)

- **Feel**: the front panel of a 1980s bench meter; meter yellow, LCD green, mono titles.
- **Colour**:

  | Role | Light | Dark | Text contrast on sheet |
  | --- | --- | --- | --- |
  | Ground | `#ecebe3` | `#15181c` | |
  | Sheet | `#fbfaf5` | `#22262c` | |
  | Ink | `#1a2016` | `#e8ecdf` | 15.9 / 12.7 |
  | Muted ink | `#59604f` | `#a9b0a0` | 6.3 / 6.8 |
  | Accent (links) | `#7a5600` | `#ffd54a` | 6.4 / 10.8 |
  | Reading strip (LCD) | ink on `#c9d6b0` | `#e8ecdf` on `#3a4a2e` | 10.9 / 8.0 |
  | Meter yellow (fills only, ink text) | `#f2a900` | `#f2a900` | ink on yellow 8.3 |
  | Hazard on hazard ground | `#b3261e` on `#f9e3df` | `#ff8a80` on `#3a1c1a` | 5.3 / 6.8 |

- **Type**: IBM Plex Mono (titles, readings), IBM Plex Sans (text).
- **Relation to illustrations**: the yellow body and LCD green come from the multimeter drawn by `elements.py`; the page echoes the figure.
- **Risk**: a strong theme can age fast and draw attention away from the content.

### D. Bench sheet with the instrument strip (hybrid)

- A's chrome, palette and type, plus C's LCD reading strip (ink on `#c9d6b0`, meter-yellow frame) as the one bold element of the page; the boldness is spent where the idea lives, nothing else changes.
- Drawn after the first review as A's boards with C's strip (see Decision).

## Mood boards

Drawn in Penpot (`oso-system`, page « Mood boards »), exported here; same content in each, light theme, the dark palette shown as swatches.

| Direction | 1440 px | 390 px |
| --- | --- | --- |
| A. Bench sheet | [a-bench-sheet-1440.png](mood-boards/a-bench-sheet-1440.png) | [a-bench-sheet-390.png](mood-boards/a-bench-sheet-390.png) |
| B. Workshop | [b-workshop-1440.png](mood-boards/b-workshop-1440.png) | [b-workshop-390.png](mood-boards/b-workshop-390.png) |
| C. Instrument panel | [c-instrument-panel-1440.png](mood-boards/c-instrument-panel-1440.png) | [c-instrument-panel-390.png](mood-boards/c-instrument-panel-390.png) |
| D. Bench sheet with the instrument strip (chosen) | [d-bench-sheet-instrument-strip-1440.png](mood-boards/d-bench-sheet-instrument-strip-1440.png) | [d-bench-sheet-instrument-strip-390.png](mood-boards/d-bench-sheet-instrument-strip-390.png) |

What the boards show:

- **Full width**: at 1440 px the guide nav, the 65-character text column and the toc with the cheat sheet use the whole sheet; nothing is left empty.
- **Illustrations**: the generated in-circuit measurement figure of guide 10 is imported unchanged; it sits naturally in A and D (same palette), on a white mat in B and C. It draws no dashed `.flow` line; it still uses blue for highlighted labels (« R1 · 100 kΩ », « mesurée »), which the colour rule below moves to ink in #246.
- **Illustrations at 390 px**: the landscape figure shrinks to about half its size and its labels fall to 5–6 px, unreadable on a phone (audit finding 7 by analogy). Whatever the direction, the figures need a portrait layout for narrow screens (meter above, circuit below), generated by `scripts/figures`, in the same style: a build brick of its own (#223), decided per figure type:

  | Figure type (guides 10 and 40) | At 390 px |
  | --- | --- |
  | Measurement (in circuit, out of circuit, diode mode, voltage drop, four-wire) | portrait: meter above, circuit below |
  | Two set-ups side by side | portrait: the two set-ups stacked |
  | Timeline | portrait: vertical timeline |
  | Cross-section, symbol and packages, visual clues, value reading | portrait as well: their 12-unit labels in a 760-wide figure render at about 5.6 px on a phone; scaling passes only with labels of 26 units or more |
  | Decision tree | kept wide in a horizontal scroll box; the text version under it is the phone reading |

- **Figure type**: figures use `system-ui`, the page IBM Plex; moving the figures to the chosen family is a refinement the style allows.
- **Reading strip**: discreet in A and B, the strongest element in C and D.

## Motion

Frequency rule first: guides are read and jumped into many times; nothing there animates beyond feedback.

| Element | Motion | Tokens |
| --- | --- | --- |
| Link, button, table row hover | colour only, gated by `(hover: hover) and (pointer: fine)` | `--duration-feedback` 120 ms, `--ease-out` |
| Press | `scale(0.97)` on buttons only | 120 ms |
| Toc active section | instant (scroll-linked, seen constantly) | none |
| Fold (`details`: toc, cheat sheet, tree text, « Pour aller plus loin », quiz) | height reveal with `grid-template-rows: 0fr → 1fr`, opacity, on `::details-content` where supported, instant elsewhere (to prove in #221) | `--duration-enter` 280 ms max |
| Mobile menu | slide from its button, `translate` + opacity, interruptible transition | 220 ms |
| Home first load | the one signature moment: the reading strip types its value once; under reduced motion the value shows at once | 280 ms, no loop |
| Block page first load | the bands enter once, staggered (in place) | `--duration-enter`, `--stagger`; reduced motion keeps the fade |
| Theme change, anchor jump | none (`scroll-behavior: auto` under reduced motion) | |

- **Reduced motion**: gentler, not zero: keep colour and opacity, drop travel and scale (`--enter-distance: 0px`, already in place); no loop anywhere. The 120 ms hover colour change stays.
- **Figures**: static. The dashed current lines that run in a loop (`.flow`) are dropped by the drawing standards of 2026-12-02. Twelve committed figures still use `.flow` (outside the decision trees), all stopped under reduced motion and all redrawn in #246 (split out of the guide retrofit #241 by the owner on 2026-12-04):
  - guide 10: voltage drop and four-wire measurement;
  - guides 00, 01, 02 and i2: capacitor discharge (00), ohmmeter, DC and AC voltmeter, current mode, diode mode (01), parallel paths and voltage drop (02), ground clip (i2);
  - the anatomy figure of guide i1, whose `.flow` is a looping halo on the selector, not a current: it becomes a static ring.
- **Never**: `transition: all`, `ease-in`, animated `height`, motion on scroll-spy updates.

## Language and formats

- **Site language** (decided, L1, see Decision): French first (the guides, the main content, are French since 2026-11-16); the frame, the menu, the home page and the 404 move to French. The block pages and the catalogue data stay English until a translation is decided: each page keeps its own correct `lang`, and English passages inside French pages carry `lang="en"` (WCAG 3.1.2). The frame follows the page language, as `Page.astro` does today: a block page (`lang="en"`) gets its frame from `en.json`, every other page from `fr.json`.
- **English version**: none now (YAGNI); the URL scheme reserves subdirectories (`/en/…`) if one is added, with reciprocal `hreflang`, self-canonicals and an autonym switcher (`Français / English`, no flag). The « FR | EN » slot in the wireframes stays empty until then.
- **Strings**: the frame strings leave the `CHROME` table of `Page.astro` for one catalogue per locale (`apps/web/src/i18n/fr.json`, `en.json`), stable semantic keys (`frame.skip`, `nav.guides`), whole sentences with placeholders, a test that fails on a missing key.
- **Formats**: French conventions in French pages: decimal comma (`4,7 kΩ`), a narrow no-break space before the unit and before `;:!?`, ISO dates in data, `Intl.NumberFormat('fr')` where code formats a number; SI prefixes and unit symbols unchanged (`kΩ`, `µF`, `mA`).

## Decision

Owner, 2026-11-29: **direction D** (bench sheet with the instrument strip) and **language L1** (French first).

Direction MCDA (scores 0–5, totals out of 500):

| Criterion | Weight | A | B | C | D |
| --- | --- | --- | --- | --- | --- |
| Bench readability, safety clarity | 30 | 5 | 4 | 4 (mono titles read slower) | 5 |
| Unity with the illustrations (owner rule) | 25 | 5 (same palette) | 3 (warm page, cool figures) | 4 (echoes the meter) | 5 |
| Distinctiveness, portfolio | 20 | 3 | 4 | 5 | 4 (the strip is the signature) |
| Reassurance for the beginner (P8) | 10 | 3 | 5 | 3 | 3 |
| Build cost and longevity | 15 | 5 | 3 (one more family) | 3 (dates fast) | 4 |
| **Total** | 100 | 440 | 370 | 395 | **445** |

Sensitivity: with distinctiveness at 35 and readability at 15, A and C tie at 410 and D stays first at 430. D's lead over A rests on distinctiveness outweighing build cost: with build cost at 20 and distinctiveness at 15, A leads (450 against 445).

Language MCDA:

| Criterion | Weight | L1 French first | L2 bilingual `/fr` + `/en` | L3 current mix |
| --- | --- | --- | --- | --- |
| Serves the main (French-speaking) audience | 35 | 5 | 5 | 2 |
| Effort | 25 | 4 | 1 (translate every guide) | 5 |
| One language per page frame | 20 | 4 | 5 | 1 |
| International reach of the portfolio | 20 | 3 | 5 | 2 |
| **Total** | 100 | **415** | 400 | 255 |

Sensitivity: with reach at 35 and audience at 20, L2 leads (400 against 385); the subdirectory scheme keeps L2 open.

Boards of D: [1440 px](mood-boards/d-bench-sheet-instrument-strip-1440.png), [390 px](mood-boards/d-bench-sheet-instrument-strip-390.png).

### Tokens of D

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `--paper` | `#f7f8fa` | `#0d1117` | page ground |
| `--sheet` | `#ffffff` | `#161b22` | sheet, cards |
| `--ink` | `#1f2933` | `#e6edf3` | text |
| `--ink-muted` | `#5f6b7a` | `#9aa7b4` | secondary text |
| `--rule` | `#d5dbe3` | `#30363d` | borders, table rules |
| `--accent` | `#1d4ed8` | `#60a5fa` | links, active item (replaces `--copper`) |
| `--accent-ink` | `#ffffff` | `#0d1117` | text on the accent: selection, skip link, schematic cartouche (replaces `--copper-ink`); 6.7 / 7.4 |
| `--accent-tint` | `#e8eefc` | `#16223a` | anecdote and analogy boxes (replaces `--copper-tint` there only, so blue stays for links); ink 12.7 / 13.4, muted ink 4.7 / 6.5, link 5.8 / 6.2 |
| `--panel` | `#f3f5f8` | `#1c232c` | table headers, table row hover, formulas (the other `--copper-tint` uses; the light value is the figure panel, the dark one sits a step above `--sheet`); ink 13.5 / 13.4, muted ink 5.0 / 6.5, link 6.1 / 6.2 |
| `--hazard`, `--hazard-bg` | `#b91c1c`, `#fdecec` | `#f87171`, `#2d1517` | safety box |
| `--lcd`, `--lcd-ink` | `#c9d6b0`, `#1a2016` | `#3a4a2e`, `#e8ecdf` | reading strip |
| `--meter` | `#f2a900` | `#f2a900` | reading strip frame (fill or 2 px border, never text) |
| `--font-sans`, `--font-mono` | IBM Plex Sans, IBM Plex Mono | | unchanged |

The dot grid and double frame of PR #32 go; the figure palette of `elements.py` becomes the page palette.

### Blue on the page, blue in the figures

The accent `#1d4ed8` and the current arrows of the figures (`#2563eb`) are nearly the same blue in light, and the same `#60a5fa` in dark. Today the figures also use blue for highlighted labels, years and formulas, not only for current (34 figures). Owner, 2026-12-03: **option A**, keep the blue accent.

| Criterion | Weight | A keep the blue accent | B another accent hue (teal `#0f766e`) | C another colour for current |
| --- | --- | --- | --- | --- |
| One meaning per colour | 35 | 3 (underline separates links; the hue is shared) | 5 | 5 |
| Continuity with D and the figures | 25 | 5 | 3 (D boards redrawn) | 3 (current is drawn in blue in 10 figures; the colour is a house choice, not IEC) |
| Contrast | 20 | 5 | 5 | 4 |
| Effort | 20 | 5 | 3 | 3 |
| **Total** | 100 | **430** | 410 | 390 |

Sensitivity: with one meaning per colour at 50 (then 20, 15, 15), B leads (430 against 400). Scores corrected on 2026-12-03 after review (C was 300 with « about 50 figures »); A stays first; the owner acknowledged the corrected matrix and the highlight rule on 2026-12-04. The dark accent equal to the current blue was not stated when the owner chose: A is already scored as sharing the hue.

Rules that keep the two blues apart:

- on the page, blue means a link or the active item; links stay underlined, so blue is never the only cue;
- in a figure, blue means current and amber means voltage (the house colours of the drawing standards); from #246 on, highlighted labels, years and formulas move from blue to ink or bold;
- the figure frame and the reading strip carry no blue (the strip uses `--lcd` and `--meter`); the anecdote and analogy box carries the accent only as its rule and pale tint, never as text other than links.

### Mascot

« Ohm », a small Omega (#230), is drawn in the figure style; this direction reserves its places:

- **Boxes**: explaining pose at the head of the anecdote and analogy boxes and of the quiz; warning pose at the head of the safety box. 24 px at 390 px, 32 px from 768 px; decorative (`alt=""`), the box keeps its text title.
- **Identity**: wordmark beside the mascot in the header; favicon from the neutral pose, legible at 16 px.
- **Figures**: may point at a detail inside a cross-section or a schematic, never on a measurement path or over a reading.
- **Not**: on every step, in the reading strip, or animated.

The poses are SVG bricks in `scripts/figures` (#230); the Penpot design system (#219) takes them as components.

### Build bricks (filed under #161)

| Issue | Brick |
| --- | --- |
| #218 | Migrate the Figma design sources to Penpot |
| #219 | Bench-sheet design system in Penpot (tokens, components) |
| #220 | Site mock-ups in Penpot (home, menu, guide in both parts, block, 404; 390, 768, 1440 px; light, dark, print) |
| #221 | Bench-sheet tokens and full-width guide layout on the site |
| #222 | Reading strip in guide steps |
| #223 | Portrait figures for narrow screens |
| #224 | French frame and string catalogue (L1) |

Existing issues the bricks absorb or depend on: #186, #188, #190, #191, #192, #193, #194, #214; the mascot (#230), the guide retrofit (#241) and the figure recolouring (#246) feed them.
