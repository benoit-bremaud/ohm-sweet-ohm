"""Tests that the component guide tracker matches the guide folders (#228)."""

from __future__ import annotations

import re
from pathlib import Path

TROUBLESHOOTING = Path(__file__).resolve().parents[2] / "troubleshooting"
TRACKER = TROUBLESHOOTING / "suivi-des-fiches.md"
MENU = TROUBLESHOOTING / "README.md"
# A component guide folder: families 1 to 8, e.g. 10_resistance.
GUIDE_DIR = re.compile(r"^[1-8]\d_")
LINK = re.compile(r"\]\((\d\d)_[^/]+/README\.md\)")


def tracker_rows() -> dict[str, tuple[int, str, str]]:
    """Map each menu number to its (figure count, status); refuse malformed rows."""
    rows: dict[str, tuple[int, str, str]] = {}
    for line in TRACKER.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|") or line.startswith(("| Ordre", "| ---")):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        assert len(cells) == 9, f"row without 9 cells: {line}"
        guide, number = cells[3], cells[5]
        assert re.fullmatch(r"[1-8]\d", number), f"bad number: {line}"
        assert guide.lstrip("[").startswith(number), f"name and number differ: {line}"
        for target in LINK.findall(guide):
            assert target == number, f"link to guide {target}: {line}"
        assert number not in rows, f"guide {number} listed twice"
        rows[number] = (int(cells[6]), cells[7], guide)
    return rows


def guide_dirs() -> dict[str, Path]:
    return {
        d.name[:2]: d
        for d in TROUBLESHOOTING.iterdir()
        if d.is_dir() and GUIDE_DIR.match(d.name)
    }


def test_every_guide_folder_has_a_row() -> None:
    assert set(guide_dirs()) <= set(tracker_rows())


def test_every_menu_guide_has_a_row() -> None:
    menu = set(re.findall(r"^\| \[?([1-8]\d) ", MENU.read_text(encoding="utf-8"), re.M))
    assert menu <= set(tracker_rows())


def test_each_table_goes_from_simple_to_complex() -> None:
    tables = TRACKER.read_text(encoding="utf-8").split("| Ordre")[1:]
    assert len(tables) == 3, f"expected 3 tables, found {len(tables)}"
    for table in tables:
        levels = [
            int(re.match(r"\d+", line.split("|")[2].strip()).group())
            for line in table.splitlines()[2:]
            if line.startswith("|")
        ]
        assert levels == sorted(levels), f"terminal counts not ascending: {levels}"


def test_figure_counts_match_the_svg_files() -> None:
    dirs = guide_dirs()
    for number, (figures, _, _) in tracker_rows().items():
        actual = len(list(dirs[number].glob("*.svg"))) if number in dirs else 0
        assert figures == actual, (
            f"guide {number}: tracker says {figures} figures, folder has {actual}"
        )


def test_status_matches_the_folder() -> None:
    dirs = guide_dirs()
    for number, (_, status, _) in tracker_rows().items():
        if number not in dirs:
            assert status.startswith("prévue"), (
                f"guide {number} has no folder: {status}"
            )
            continue
        figures = [
            p for p in dirs[number].glob("*.svg") if not p.name.startswith("arbre-")
        ]
        expected = {"illustrée", "relue"} if figures else {"rédigée", "relue"}
        assert status in expected, f"guide {number} is {status}, expected {expected}"


def test_every_written_guide_links_to_its_folder() -> None:
    dirs = guide_dirs()
    for number, (_, _, guide) in tracker_rows().items():
        links = re.findall(r"\]\(([^)]*)\)", guide)
        if number in dirs:
            assert links == [f"{dirs[number].name}/README.md"], (
                f"guide {number}: {guide}"
            )
        else:
            assert not links, f"guide {number} has no folder but links: {guide}"
