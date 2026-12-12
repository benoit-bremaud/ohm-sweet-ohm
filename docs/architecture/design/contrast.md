# Contrast of direction D

WCAG 2.2 contrast of every colour pair the D components use, computed from the token values (#219).

- Source: the « Tokens of D » table of [design-direction.md](design-direction.md), equal to the Penpot sets `target/color/light` and `target/color/dark` (checked by `scripts/figures/test_design_tokens.py`).
- Floors: 4.5:1 for text (1.4.3), 3:1 for focus ring, active bar and safety rule (1.4.11).
- Exempt: `color.rule` borders and table rules (decorative, never the only boundary of a control) and `color.meter` (decorative frame of the reading strip, never text).
- `color.focus` is `{color.accent}`.
- Regenerate the table: `python3 scripts/figures/design_tokens.py`; the test fails when this table is stale. Ratios are shown rounded to 0.01 but compared unrounded.

| Pair | Foreground | Background | Theme | Ratio | Required | Pass |
| --- | --- | --- | --- | --- | --- | --- |
| text on the page | `color.ink` | `color.paper` | light | 13.89 | 4.5 | yes |
| text on the page | `color.ink` | `color.paper` | dark | 16.02 | 4.5 | yes |
| text on sheets and cards | `color.ink` | `color.sheet` | light | 14.76 | 4.5 | yes |
| text on sheets and cards | `color.ink` | `color.sheet` | dark | 14.64 | 4.5 | yes |
| table header, hover, formula | `color.ink` | `color.panel` | light | 13.51 | 4.5 | yes |
| table header, hover, formula | `color.ink` | `color.panel` | dark | 13.40 | 4.5 | yes |
| anecdote and analogy boxes | `color.ink` | `color.accent-tint` | light | 12.69 | 4.5 | yes |
| anecdote and analogy boxes | `color.ink` | `color.accent-tint` | dark | 13.42 | 4.5 | yes |
| safety box text | `color.ink` | `color.hazard-bg` | light | 12.92 | 4.5 | yes |
| safety box text | `color.ink` | `color.hazard-bg` | dark | 14.43 | 4.5 | yes |
| secondary text on the page | `color.ink-muted` | `color.paper` | light | 5.11 | 4.5 | yes |
| secondary text on the page | `color.ink-muted` | `color.paper` | dark | 7.71 | 4.5 | yes |
| secondary text, captions | `color.ink-muted` | `color.sheet` | light | 5.43 | 4.5 | yes |
| secondary text, captions | `color.ink-muted` | `color.sheet` | dark | 7.05 | 4.5 | yes |
| table head labels | `color.ink-muted` | `color.panel` | light | 4.97 | 4.5 | yes |
| table head labels | `color.ink-muted` | `color.panel` | dark | 6.46 | 4.5 | yes |
| secondary text in boxes | `color.ink-muted` | `color.accent-tint` | light | 4.67 | 4.5 | yes |
| secondary text in boxes | `color.ink-muted` | `color.accent-tint` | dark | 6.47 | 4.5 | yes |
| links on the page | `color.accent` | `color.paper` | light | 6.31 | 4.5 | yes |
| links on the page | `color.accent` | `color.paper` | dark | 7.44 | 4.5 | yes |
| links, active nav item | `color.accent` | `color.sheet` | light | 6.70 | 4.5 | yes |
| links, active nav item | `color.accent` | `color.sheet` | dark | 6.80 | 4.5 | yes |
| link on hover or pressed card | `color.accent` | `color.panel` | light | 6.14 | 4.5 | yes |
| link on hover or pressed card | `color.accent` | `color.panel` | dark | 6.23 | 4.5 | yes |
| link in boxes | `color.accent` | `color.accent-tint` | light | 5.77 | 4.5 | yes |
| link in boxes | `color.accent` | `color.accent-tint` | dark | 6.24 | 4.5 | yes |
| selection, skip link | `color.accent-ink` | `color.accent` | light | 6.70 | 4.5 | yes |
| selection, skip link | `color.accent-ink` | `color.accent` | dark | 7.44 | 4.5 | yes |
| safety box title | `color.hazard` | `color.hazard-bg` | light | 5.66 | 4.5 | yes |
| safety box title | `color.hazard` | `color.hazard-bg` | dark | 6.17 | 4.5 | yes |
| faulty verdict in a table | `color.hazard` | `color.sheet` | light | 6.47 | 4.5 | yes |
| faulty verdict in a table | `color.hazard` | `color.sheet` | dark | 6.25 | 4.5 | yes |
| faulty verdict in a table on the page | `color.hazard` | `color.paper` | light | 6.09 | 4.5 | yes |
| faulty verdict in a table on the page | `color.hazard` | `color.paper` | dark | 6.84 | 4.5 | yes |
| faulty verdict, hovered row | `color.hazard` | `color.panel` | light | 5.92 | 4.5 | yes |
| faulty verdict, hovered row | `color.hazard` | `color.panel` | dark | 5.72 | 4.5 | yes |
| link in the safety box | `color.accent` | `color.hazard-bg` | light | 5.87 | 4.5 | yes |
| link in the safety box | `color.accent` | `color.hazard-bg` | dark | 6.71 | 4.5 | yes |
| reading strip | `color.lcd-ink` | `color.lcd` | light | 10.88 | 4.5 | yes |
| reading strip | `color.lcd-ink` | `color.lcd` | dark | 7.96 | 4.5 | yes |
| focus ring | `color.focus` | `color.paper` | light | 6.31 | 3.0 | yes |
| focus ring | `color.focus` | `color.paper` | dark | 7.44 | 3.0 | yes |
| focus ring | `color.focus` | `color.sheet` | light | 6.70 | 3.0 | yes |
| focus ring | `color.focus` | `color.sheet` | dark | 6.80 | 3.0 | yes |
| focus ring | `color.focus` | `color.panel` | light | 6.14 | 3.0 | yes |
| focus ring | `color.focus` | `color.panel` | dark | 6.23 | 3.0 | yes |
| focus ring | `color.focus` | `color.accent-tint` | light | 5.77 | 3.0 | yes |
| focus ring | `color.focus` | `color.accent-tint` | dark | 6.24 | 3.0 | yes |
| focus ring | `color.focus` | `color.hazard-bg` | light | 5.87 | 3.0 | yes |
| focus ring | `color.focus` | `color.hazard-bg` | dark | 6.71 | 3.0 | yes |
| active nav item bar | `color.accent` | `color.sheet` | light | 6.70 | 3.0 | yes |
| active nav item bar | `color.accent` | `color.sheet` | dark | 6.80 | 3.0 | yes |
| safety box left rule | `color.hazard` | `color.hazard-bg` | light | 5.66 | 3.0 | yes |
| safety box left rule | `color.hazard` | `color.hazard-bg` | dark | 6.17 | 3.0 | yes |
