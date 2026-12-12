"""Tests of design_tokens (#219): Penpot target sets equal the D table, contrast passes."""

from __future__ import annotations

import runpy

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
    text = (
        "### Tokens of D\n\n| `--a`, `--b` | `#000000` | `#ffffff`, `#eeeeee` | x |\n"
    )
    with pytest.raises(ValueError, match="does not match"):
        dt.direction_table(text)


@pytest.mark.parametrize("theme", dt.THEMES)
def test_penpot_target_set_equals_the_direction_table(theme: str) -> None:
    colours = dt.penpot_colours(TOKENS, theme)
    focus = colours.pop("focus")
    assert colours == TABLE[theme]
    assert focus == TABLE[theme]["accent"]
    assert (
        TOKENS[f"target/color/{theme}"]["color"]["focus"]["$value"] == "{color.accent}"
    )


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
    [
        ("#000000", "#ffffff", 21.0),
        ("#ffffff", "#ffffff", 1.0),
        ("#777777", "#ffffff", 4.48),
    ],
)
def test_contrast_matches_wcag_reference_values(
    fg: str, bg: str, expected: float
) -> None:
    assert round(dt.contrast(fg, bg), 2) == expected
    assert dt.contrast(bg, fg) == dt.contrast(fg, bg)


@pytest.mark.parametrize(
    "row",
    dt.contrast_rows(dt.direction_colours()),
    ids=lambda r: f"{r[0]}-on-{r[1]}-{r[2]}",
)
def test_every_pair_meets_its_wcag_ratio(row: tuple) -> None:
    fg, bg, theme, ratio, need, _ = row
    assert ratio >= need, f"{fg} on {bg} ({theme}) is {ratio:.3f}:1, needs {need}:1"


def test_committed_contrast_table_is_current() -> None:
    doc = dt.CONTRAST_DOC.read_text(encoding="utf-8")
    table = doc[doc.index("| Pair |") :]
    assert table == dt.contrast_table(dt.direction_colours())


def test_contrast_table_flags_a_failing_pair() -> None:
    grey = {name: "#ffffff" for name in TABLE["light"]} | {"focus": "#ffffff"}
    assert "| NO |" in dt.contrast_table({"light": grey, "dark": grey})


def test_rounding_never_turns_a_failing_ratio_into_a_pass() -> None:
    # #008676 on white is 4.4952:1: it shows as 4.50 but fails the 4.5:1 floor.
    colours = {name: "#ffffff" for name in TABLE["light"]} | {"focus": "#ffffff"}
    colours["ink"] = "#008676"
    row = dt.contrast_rows({"light": colours, "dark": colours})[0]
    assert row[3] < 4.5
    assert "| 4.50 | 4.5 | NO |" in dt.contrast_table(
        {"light": colours, "dark": colours}
    )


def test_main_prints_the_committed_table(capsys: pytest.CaptureFixture[str]) -> None:
    runpy.run_path(str(dt.__file__), run_name="__main__")
    doc = dt.CONTRAST_DOC.read_text(encoding="utf-8")
    assert capsys.readouterr().out == doc[doc.index("| Pair |") :]
