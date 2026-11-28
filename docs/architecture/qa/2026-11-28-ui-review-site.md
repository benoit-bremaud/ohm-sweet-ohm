# UI review — whole site — 2026-11-28

Audit of the current front (home redirect, menu, a guide, a block page, the 404) before the total redesign of epic #161 (issue #178): 27 out of 45, with two Must findings that break the guide pages at 390 and 768 px and the schematic in dark mode.

**URL / build:** `http://localhost:4321` (astro dev) @ `ba9b180`; block page on `https://ohm.benoitbremaud.fr` (see Checks) · **Tool:** Playwright MCP (Chromium) · **Widths:** 390 / 768 / 1440 (innerWidth; the content width is 15 px less when the scrollbar shows)
**Scheme and motion:** dark, `prefers-reduced-motion: reduce` for every capture
**Mode:** Read (guides, block page), secondary Operate (the guide menu is scanned and searched by eye) · **Invention level:** Extend (the drawing-sheet world decided in PR #32)

Pages reviewed:

- `/` answers `302` to `/depannage/`: no page to review.
- `/depannage`: the menu (French).
- `/depannage/10_resistance`: one guide, 19,000 px tall, 8 figures (French).
- `/blocks/led-resistor-basic`: block page (English).
- `/zzz`: the 404 page (English).

Screenshots (dark unless noted; the dark pill at the bottom of each capture is the Astro dev toolbar, dev only):

- `2026-11-28-ui-review-depannage-1440-dark.png`, `…-768-dark.png`, `…-390-dark.png`, `…-menu-390-dark.png`
- `2026-11-28-ui-review-guide-1440-dark.png`, `…-390-dark.png`, `…-focus-1440-dark.png`
- `2026-11-28-ui-review-block-1440-dark.png`, `…-390-dark.png` (production)
- Light pass: `2026-11-28-ui-review-depannage-1440.png`, `2026-11-28-ui-review-guide-390.png`
- `2026-11-28-ui-review-404-1440-dark.png`, `…-390-dark.png`

## Decisions in conflict with doctrine (not defects)

| Choice | Conflicts with | Decided on | Source | Reopen? |
| --- | --- | --- | --- | --- |
| The wordmark is plain text, not a link | Usual wordmark-to-home convention | 2026-10 (block page, `feat/18-web`), kept after #111 | `PROJECT_LOG.md` line 134, PR #25 (`Page.astro` comment) | Yes, with the home page of #161 |
| `/` redirects `302` to `/depannage/` | A site entry page | 2026-11-23 (MCDA 420/500) | `PROJECT_LOG.md` line 347 | Yes, replaced by the home page of #161 |
| The troubleshooting guides are French while the frame of the block page and the 404 are English | One language per site | 2026-11-16 (epic #79) | `CLAUDE.md` (Language), `Page.astro` `CHROME` table | Yes, in the i18n part of #181 |

## Scores

| Dimension | Score /5 | Evidence |
| --- | --- | --- |
| Hierarchy | 3 | Guide: one `h1`, lead, safety note, clear. Menu: the menu `h2` starts at y = 1,708 px at 390 (two screens) and y = 1,024 px at 1440 (below the first viewport); no primary action |
| Typography | 4 | IBM Plex Sans 400/600 and Mono 400 loaded (`document.fonts`), 16 px body, one display size, balanced headings; line length 85–90 characters on guides at 1440 (see finding 1), outside the 45–75 measure |
| Layout and rhythm | 2 | Guides overflow horizontally at 390 and 768 (finding 1); at 1440 text pages use 624–773 px of a 1,280 px sheet (`…-guide-1440-dark.png`); 12 three-column tables at 325 px (`…-menu-390-dark.png`) |
| Colour and contrast | 3 | Rendered text pairs: 0 failures on 5 pages in dark and on the menu (1440, 390), the guide (1440, 390) and the 404 (390) in light (measurement script, `…-depannage-1440.png`, `…-guide-390.png`). The schematic strokes fail in dark mode (finding 2) |
| States | 3 | Focus: 2 px copper outline on the skip link and the back link (`…-guide-focus-1440-dark.png`); table row hover is a 120 ms colour change. The 404 is a dead end (finding 3). Hover not checked on the render |
| Motion | 4 | Reduced motion honoured: `--enter-distance: 0px`, the block page keeps a fade on 3 elements; no animation on the guide (0 animated elements measured); hover transition 120 ms colour only |
| Accessibility | 3 | `lang` correct (`fr` on guides and menu, `en` elsewhere), skip link, one `h1`, `main` landmark, 9 images all with `alt`. Reflow broken at 390 and 768 (finding 1); menu links 20 px high (finding 6); no favicon |
| Content resilience | 1 | Guide at 390: `scrollWidth` 797 against 375, headings and paragraphs cut by the viewport (`…-guide-390-dark.png`); at 768: 813 against 753 |
| AI tells | 4 | Decided motif (drawing sheet), no gradient text, no cards row, no eyebrow; the dot-grid body background and the double frame are decoration owned by PR #32 |
| **Total** | **27/45** | Same total as the 2026-10-16 "before" review (27/45); the "after" review of PR #32 was 36/45 on the block page only |

## Findings

| # | Severity | Dimension | Evidence | Finding | Proposed fix |
| --- | --- | --- | --- | --- | --- |
| 1 | Must | Content resilience, Layout | `…-guide-390-dark.png`; at 390 `.prose` is 325 px but its grid track is 772.6 px; the sources `ul` has `min-content` 773 px (long unbreakable URLs); `scrollWidth` 797 / 375 at 390, 813 / 753 at 768 | Every guide is wider than the screen on a phone and a tablet: the text is cut and the page scrolls sideways (WCAG 1.4.10 reflow). At 1440 the same track widens the column to 773 px, beyond the `--measure` of 65ch | `grid-template-columns: minmax(0, 1fr)` on `.prose` and `overflow-wrap: anywhere` on its links (`GuideProse.astro`); re-measure at 390, 768, 1440 |
| 2 | Must | Colour and contrast | `…-block-1440-dark.png`, `…-block-390-dark.png`; schematic SVG strokes `#840000` (17), `#006464` (4) on `--sheet` `#171f27` (transparent SVG, `Schematic.astro` `background: var(--sheet)`); ratios computed by hand: about 1.6:1 and 2.4:1 | In dark mode the symbols of the schematic, the main picture of a block, are barely visible; below 3:1 for graphics (WCAG 1.4.11). The token `--figure-mat` (white, "figures keep this mat in both themes") exists and is applied to guide figures only | Give the schematic `<img>` the `--figure-mat` background like `GuideProse.astro`, or recolour the SVG per theme; re-measure on a rendered capture |
| 3 | Should | States | `…-404-1440-dark.png`; `/zzz`: 0 links in `main`, wordmark not a link, text in English on a site whose main content is French | The 404 is a dead end: no way back to the guides | Link to `/depannage/` from the 404; decide the language of the 404 (i18n, #181) |
| 4 | Should | Hierarchy | menu `h2` at y = 1,708 px (390) and 1,024 px (1440); `…-depannage-menu-390-dark.png`; 77 body rows (89 `<tr>`, 12 header rows), 45 linked and 32 not; 17 rows show an issue number (`#81`), 6 of them unlinked and 11 linked | The menu is the point of the page but sits under two screens of reading notes; unfinished rows and tracker numbers are shown to readers | Menu first, notes after or folded; hide unlinked rows and issue numbers from the public page (source: `troubleshooting/README.md`) |
| 5 | Should | Layout and rhythm | `…-guide-1440-dark.png`, `…-depannage-1440-dark.png`: right 40% of the sheet empty; page height 19,261 px (guide, measured by script, not on a capture) with no table of contents, no previous / next | Long reference pages without in-page navigation; wide screens unused | In the redesign: sticky table of contents on wide screens, previous / next guide links |
| 6 | Should | Accessibility | Menu links are 20 px high (line boxes in `td`); 161 undersized targets; spacing check (24 px circle against every other target) found 0 intersections, so WCAG 2.5.8 AA holds by the spacing exception | Below the house 44 px target on the menu | Make the whole cell or row the target, or add block padding to the links |
| 7 | Should | Content resilience | Decision tree figure: intrinsic 1,524 × 2,080 px, shown 773 × 1,054 px (scale 0.51) at 1440; after finding 1 is fixed it would show at about 0.21 at 390 (computed, not rendered) | Diagram text is not legible on a phone; the text version exists in a `details` fold, so the content stays available: Should, not Must | Redesign the trees for narrow screens, or open the figure full size on tap (needs no script: link to the image) |
| 8 | Nice | Typography | `…-guide-1440-dark.png`: back link reads "←Dépannage" with no gap; `.crumb a { display: inline-flex }` turns the `'← '` generated content into a flex item and drops its trailing space | The arrow touches the word | `gap: 0.25em` on `.crumb a` |
| 9 | Nice | States | `/favicon.ico` answers 404 on dev and production, one console error per page load | No favicon: a failed request on every first visit and a blank tab icon | Add an icon (already planned: issue #33) |
| 10 | Nice | Hierarchy | `/blocks` answers 404 on production; the block page is reachable only by its URL | No route to the catalogue | Part of the home page and information architecture of #161 |
| 11 | Nice | Typography | Guide titles keep the file numbering ("10 Résistance") in the `h1` and the `title` | The numbering is an authoring order, not a reader title | Decide in the content part of #161 |

## Checks

- Run: Chromium at 390 / 768 / 1440 in dark with reduced motion; light pass with reduced motion at 390 and 1440 on `/depannage` and the guide (same results as dark: guide overflow 797 / 375 at 390, 0 contrast failures) and the 404 at 390; measurement script (overflow, targets, overlap, contrast, header) on `/depannage` (3 widths), the guide (390, 768, 1440), the 404 (390, 1440) and the block page (390, 1440); tab focus on the guide; spacing check of small targets; `document.fonts`; `scrollWidth` and grid track diagnosis on the guide.
- Not run: light scheme on the block page and on the 404 at 1440 (the 2026-10-16 review covered `/blocks` only); Firefox and WebKit; 768 px on the 404 and on the block page; hover on the render (transition read from computed style only); the full-motion pass; the 502 page (no catalogue database locally: `/blocks/led-resistor-basic` answers 502 on the dev server, so the block page was reviewed on production, read-only, assuming the deployed build matches `ba9b180`); empty and long-content states of the block page (a single block exists).
- Limits: all captures are viewport-only (no full-page capture; long-page facts such as height and menu position come from the measurement script); contrast ignores background images and gradients; the schematic ratios in finding 2 are hand computed from the SVG colours and the page token, not measured from pixels; Playwright reports `innerWidth` 390 but `clientWidth` 375 with the classic scrollbar.

## Follow-up

- Findings → issues: U1 #186, U2 #187, U3 #190, U4 #191, U5 #192, U6 #193, U7 #194, U8 #201, U9 #200, U10 #198, U11 #202.
