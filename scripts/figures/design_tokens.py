"""Design tokens of direction D (#219): read them, compare them, measure their contrast.

The token table of docs/architecture/design/design-direction.md is the decision; the Penpot
sets target/color/light and target/color/dark (exported to oso-system.tokens.json) must equal
it. Contrast follows WCAG 2.2: relative luminance, ratio (L1 + 0.05) / (L2 + 0.05).
"""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DIRECTION = REPO / "docs/architecture/design/design-direction.md"
TOKENS = REPO / "docs/architecture/design/penpot/oso-system.tokens.json"
CONTRAST_DOC = REPO / "docs/architecture/design/contrast.md"
THEMES = ("light", "dark")

TEXT, GRAPHIC = 4.5, 3.0
# (foreground, background, required ratio, where it is used); foreground first.
PAIRS: tuple[tuple[str, str, float, str], ...] = (
    ("ink", "paper", TEXT, "text on the page"),
    ("ink", "sheet", TEXT, "text on sheets and cards"),
    ("ink", "panel", TEXT, "table header, hover, formula"),
    ("ink", "accent-tint", TEXT, "anecdote and analogy boxes"),
    ("ink", "hazard-bg", TEXT, "safety box text"),
    ("ink-muted", "paper", TEXT, "secondary text on the page"),
    ("ink-muted", "sheet", TEXT, "secondary text, captions"),
    ("ink-muted", "panel", TEXT, "table head labels"),
    ("ink-muted", "accent-tint", TEXT, "secondary text in boxes"),
    ("accent", "paper", TEXT, "links on the page"),
    ("accent", "sheet", TEXT, "links, active nav item"),
    ("accent", "panel", TEXT, "link on hover or pressed card"),
    ("accent", "accent-tint", TEXT, "link in boxes"),
    ("accent-ink", "accent", TEXT, "selection, skip link"),
    ("hazard", "hazard-bg", TEXT, "safety box title"),
    ("hazard", "sheet", TEXT, "faulty verdict in a table"),
    ("hazard", "paper", TEXT, "faulty verdict in a table on the page"),
    ("hazard", "panel", TEXT, "faulty verdict, hovered row"),
    ("accent", "hazard-bg", TEXT, "link in the safety box"),
    ("lcd-ink", "lcd", TEXT, "reading strip"),
    ("focus", "paper", GRAPHIC, "focus ring"),
    ("focus", "sheet", GRAPHIC, "focus ring"),
    ("focus", "panel", GRAPHIC, "focus ring"),
    ("focus", "accent-tint", GRAPHIC, "focus ring"),
    ("focus", "hazard-bg", GRAPHIC, "focus ring"),
    ("accent", "sheet", GRAPHIC, "active nav item bar"),
    ("hazard", "hazard-bg", GRAPHIC, "safety box left rule"),
)


def direction_table(text: str | None = None) -> dict[str, dict[str, str]]:
    """Colour tokens of the « Tokens of D » table: {theme: {name: hex}}."""
    text = DIRECTION.read_text(encoding="utf-8") if text is None else text
    section = text.split("### Tokens of D", 1)[1].split("\n### ", 1)[0]
    table: dict[str, dict[str, str]] = {theme: {} for theme in THEMES}
    for line in section.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3 or "#" not in cells[1]:
            continue
        names = re.findall(r"`--([a-z-]+)`", cells[0])
        for theme, cell in zip(THEMES, cells[1:3], strict=True):
            values = re.findall(r"`(#[0-9a-f]{6})`", cell)
            if len(values) != len(names):
                raise ValueError(f"token row does not match its values: {line}")
            table[theme].update(zip(names, values, strict=True))
    return table


def direction_colours() -> dict[str, dict[str, str]]:
    """The direction table plus focus, which aliases accent as in the Penpot sets."""
    return {
        theme: {**c, "focus": c["accent"]} for theme, c in direction_table().items()
    }


def penpot_colours(tokens: dict, theme: str) -> dict[str, str]:
    """Colour tokens of the Penpot set target/color/<theme>, references resolved."""
    raw = {
        name: token["$value"]
        for name, token in tokens[f"target/color/{theme}"]["color"].items()
    }
    return {name: _resolve(raw, value) for name, value in raw.items()}


def _resolve(raw: dict[str, str], value: str) -> str:
    seen: set[str] = set()
    while match := re.fullmatch(r"\{color\.([a-z-]+)\}", value):
        if match[1] in seen:
            raise ValueError(f"token reference loop at {match[1]}")
        seen.add(match[1])
        value = raw[match[1]]
    return value


def load_tokens() -> dict:
    return json.loads(TOKENS.read_text(encoding="utf-8"))


def luminance(hex_colour: str) -> float:
    channels = [int(hex_colour[i : i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (
        c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels
    )
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(foreground: str, background: str) -> float:
    high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def contrast_rows(colours: dict[str, dict[str, str]]) -> list[tuple]:
    """(fg, bg, theme, ratio, required, use) for every pair and theme; ratio not rounded."""
    return [
        (fg, bg, theme, contrast(colours[theme][fg], colours[theme][bg]), need, use)
        for fg, bg, need, use in PAIRS
        for theme in THEMES
    ]


def contrast_table(colours: dict[str, dict[str, str]]) -> str:
    """The Markdown table committed in contrast.md."""
    lines = [
        "| Pair | Foreground | Background | Theme | Ratio | Required | Pass |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for fg, bg, theme, ratio, need, use in contrast_rows(colours):
        verdict = "yes" if ratio >= need else "NO"
        lines.append(
            f"| {use} | `color.{fg}` | `color.{bg}` | {theme} | {ratio:.2f} | {need} | {verdict} |"
        )
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    print(contrast_table(direction_colours()), end="")
