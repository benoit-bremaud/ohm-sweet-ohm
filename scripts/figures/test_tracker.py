"""Tests that the component guide tracker matches the guide folders (#228)."""

from __future__ import annotations

import re
from pathlib import Path

TROUBLESHOOTING = Path(__file__).resolve().parents[2] / "troubleshooting"
TRACKER = TROUBLESHOOTING / "suivi-des-fiches.md"
# A component guide folder: families 1 to 8, e.g. 10_resistance.
GUIDE_DIR = re.compile(r"^[1-8]\d_")


def tracker_rows() -> dict[str, tuple[int, str]]:
    """Map each menu number to its (figure count, status) from the tracker tables."""
    rows: dict[str, tuple[int, str]] = {}
    for line in TRACKER.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 9 or not cells[5].isdigit():
            continue
        assert cells[5] not in rows, f"guide {cells[5]} listed twice"
        rows[cells[5]] = (int(cells[6]), cells[7])
    return rows


def guide_dirs() -> dict[str, Path]:
    return {d.name[:2]: d for d in TROUBLESHOOTING.iterdir() if d.is_dir() and GUIDE_DIR.match(d.name)}


def test_every_guide_folder_has_a_row() -> None:
    assert set(guide_dirs()) <= set(tracker_rows())


def test_figure_counts_match_the_svg_files() -> None:
    dirs = guide_dirs()
    for number, (figures, _) in tracker_rows().items():
        actual = len(list(dirs[number].glob("*.svg"))) if number in dirs else 0
        assert figures == actual, f"guide {number}: tracker says {figures} figures, folder has {actual}"


def test_status_matches_the_folder() -> None:
    dirs = guide_dirs()
    for number, (_, status) in tracker_rows().items():
        if number not in dirs:
            assert status.startswith("prévue"), f"guide {number} has no folder but is {status}"
            continue
        extra = [p for p in dirs[number].glob("*.svg") if p.name != "arbre-1.svg"]
        expected = {"rédigée"} if not extra else {"illustrée", "relue"}
        assert status in expected, f"guide {number} is {status}, expected one of {sorted(expected)}"
