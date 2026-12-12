"""Tests of design_tokens (#219): Penpot target sets equal the D table, contrast passes."""

from __future__ import annotations

import pytest

import design_tokens as dt

TABLE = dt.direction_table()
TOKENS = dt.load_tokens()


def test_direction_table_holds_the_fourteen_colours_of_d() -> None:
    for theme in dt.THEMES:
        assert len(TABLE[theme]) == 14
    assert TABLE["light"]["paper"] == "#f7f8fa"
    assert TABLE["dark"]["hazard-bg"] == "#2d1517"
    assert TABLE["light"]["meter"] == TABLE["dark"]["meter"] == "#f2a900"


def test_direction_table_refuses_a_row_with_missing_values() -> None:
    text = "### Tokens of D\n\n| `--a`, `--b` | `#000000` | `#ffffff`, `#eeeeee` | x |\n"
    with pytest.raises(ValueError, match="does not match"):
        dt.direction_table(text)


@pytest.mark.parametrize("theme", dt.THEMES)
def test_penpot_target_set_equals_the_direction_table(theme: str) -> None:
    colours = dt.penpot_colours(TOKENS, theme)
    focus = colours.pop("focus")
    assert colours == TABLE[theme]
    assert focus == TABLE[theme]["accent"]


def test_penpot_target_themes_use_the_target_sets() -> None:
    themes = {
        theme["name"]: theme["selectedTokenSets"]
        for theme in TOKENS["$themes"]
        if theme["group"] == "target"
    }
    for theme in dt.THEMES:
        assert themes[theme] == {
            f"target/color/{theme}": "enabled",
            "target/base": "enabled",
            "size": "enabled",
        }


def test_code_mirror_sets_are_kept_until_221() -> None:
    assert {"color/light", "color/dark", "size"} <= set(TOKENS)


def test_reference_loop_is_refused() -> None:
    tokens = {
        "target/color/light": {
            "color": {"a": {"$value": "{color.b}"}, "b": {"$value": "{color.a}"}}
        }
    }
    with pytest.raises(ValueError, match="loop"):
        dt.penpot_colours(tokens, "light")


@pytest.mark.parametrize(
    ("fg", "bg", "expected"),
    [("#000000", "#ffffff", 21.0), ("#ffffff", "#ffffff", 1.0), ("#777777", "#ffffff", 4.48)],
)
def test_contrast_matches_wcag_reference_values(fg: str, bg: str, expected: float) -> None:
    assert round(dt.contrast(fg, bg), 2) == expected
    assert dt.contrast(bg, fg) == dt.contrast(fg, bg)


def _focus(table: dict[str, dict[str, str]]) -> dict[str, dict[str, str]]:
    return {theme: {**table[theme], "focus": table[theme]["accent"]} for theme in table}


@pytest.mark.parametrize(
    "row", dt.contrast_rows(_focus(TABLE)), ids=lambda r: f"{r[0]}-on-{r[1]}-{r[2]}"
)
def test_every_pair_meets_its_wcag_ratio(row: tuple) -> None:
    fg, bg, theme, ratio, need, _ = row
    assert ratio >= need, f"{fg} on {bg} ({theme}) is {ratio}:1, needs {need}:1"


def test_committed_contrast_table_is_current() -> None:
    doc = dt.CONTRAST_DOC.read_text(encoding="utf-8")
    assert dt.contrast_table(_focus(TABLE)) in doc


def test_contrast_table_flags_a_failing_pair() -> None:
    grey = {name: "#ffffff" for name in TABLE["light"]} | {"focus": "#ffffff"}
    assert "| NO |" in dt.contrast_table({"light": grey, "dark": grey})
