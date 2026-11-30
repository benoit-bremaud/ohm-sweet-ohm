"""Generic DIN-rail drawing bricks (plain SVG strings, standard library only).

Parametric and vendor-neutral: a TH35 rail, modular devices, terminal blocks, a DIN-mount power
supply and a cable duct. Sizes are given in millimetres and drawn at MM figure units per mm.
Each brick returns SVG markup positioned in the figure's coordinates, plus the points a wire
attaches to, like the instruments of `elements`. Colours come from the theme classes of
`elements.STYLE`; the lamps, the lever and the screw rims use fixed colours. Devices and blocks
are stylised front views, not to scale in height. Only `cable_duct` returns no attach point.
"""

from __future__ import annotations

from typing import NamedTuple

from elements import Point, text

MM = 4  # figure units per millimetre
RAIL_WIDTH_MM = 35  # TH35 rail
MODULE_MM = 18  # width of one modular device module
DEVICE_HEIGHT_MM = 45  # stylised: the front window only, not the whole body
TERMINAL_KINDS = ("screw", "push-in")
LAMP_COLOURS = {"green": "#22c55e", "red": "#ef4444", "amber": "#f59e0b"}
SLOT_PITCH_MM = 25  # spacing of the oblong holes of a rail
SLOT_MM = (15, 5.2)  # length and width of one oblong hole


class Terminals(NamedTuple):
    """Attach points of a device: one per pole on the top row and on the bottom row."""

    top: tuple[Point, ...]
    bottom: tuple[Point, ...]


class Outputs(NamedTuple):
    """Attach points of a power supply: line, neutral in, then plus and minus out."""

    line: Point
    neutral: Point
    plus: Point
    minus: Point


def _positive(name: str, value: float) -> None:
    if value <= 0:
        raise ValueError(f"{name} must be positive, got {value}")


def _count(name: str, value: int) -> None:
    if value < 1:
        raise ValueError(f"{name} must be 1 at least, got {value}")


def th35_rail(x: float, y: float, length_mm: float) -> tuple[str, Point, Point]:
    """TH35 rail whose top-left corner is (x, y), `length_mm` long, with its oblong holes.

    Returns (svg, left end, right end), the ends being the middle of each short side.
    """
    _positive("rail length", length_mm)
    w, h = length_mm * MM, RAIL_WIDTH_MM * MM
    o = f'  <g data-brick="rail" data-length-mm="{length_mm:g}">\n'
    o += f'    <rect class="panel" x="{x}" y="{y}" width="{w:g}" height="{h}" rx="2" stroke-width="1.5"/>\n'
    for edge in (y + 2.5 * MM, y + h - 2.5 * MM):  # folded flanges
        o += f'    <path class="grid" d="M{x} {edge} H{x + w:g}"/>\n'
    slots = int(length_mm // SLOT_PITCH_MM)
    for i in range(slots):
        sx = x + SLOT_PITCH_MM * (i + 0.5) * MM
        o += f'    <rect class="bg" x="{sx - SLOT_MM[0] / 2 * MM:g}" y="{y + (h - SLOT_MM[1] * MM) / 2:g}" width="{SLOT_MM[0] * MM:g}" height="{SLOT_MM[1] * MM:g}" rx="{SLOT_MM[1] / 2 * MM:g}"/>\n'
    o += "  </g>\n"
    return o, (x, y + h / 2), (x + w, y + h / 2)


def modular_device(
    x: float,
    y: float,
    modules: int,
    label: str,
    toggle: bool = False,
    lamp: str | None = None,
) -> tuple[str, Terminals]:
    """Modular device front (breaker, relay...) of `modules` × 18 mm, top-left corner (x, y).

    `toggle` draws a lever, `lamp` ("green", "red" or "amber") a lit lamp above it. Returns (svg, Terminals):
    one screw per module on the top and bottom rows.
    """
    _count("modules", modules)
    if lamp is not None and lamp not in LAMP_COLOURS:
        raise ValueError(f"unknown lamp {lamp!r}, expected one of {list(LAMP_COLOURS)}")
    w, h = modules * MODULE_MM * MM, DEVICE_HEIGHT_MM * MM
    o = f'  <g data-brick="device" data-modules="{modules}">\n'
    o += f'    <rect class="panel" x="{x}" y="{y}" width="{w}" height="{h}" rx="4" stroke-width="1.5"/>\n'
    top: list[Point] = []
    bottom: list[Point] = []
    for i in range(modules):
        cx = x + (i + 0.5) * MODULE_MM * MM
        top.append((cx, y + 5 * MM))
        bottom.append((cx, y + h - 5 * MM))
        for sy in (y + 5 * MM, y + h - 5 * MM):
            o += f'    <circle class="bg" cx="{cx:g}" cy="{sy:g}" r="{2.5 * MM}" stroke="#5f6b7a" stroke-width="1.5"/>\n'
            o += f'    <path class="wire" style="stroke-width:1.5" d="M{cx - 1.5 * MM:g} {sy:g} H{cx + 1.5 * MM:g}"/>\n'
    mid = y + h / 2
    if toggle:
        lx = x + w / 2
        o += f'    <rect class="bg" x="{lx - 4 * MM:g}" y="{mid - 5 * MM:g}" width="{8 * MM}" height="{10 * MM}" rx="3" stroke="#5f6b7a" stroke-width="1.5"/>\n'
        o += f'    <rect x="{lx - 2 * MM:g}" y="{mid - 4 * MM:g}" width="{4 * MM}" height="{5 * MM}" rx="2" fill="#5f6b7a"/>\n'
    if lamp is not None:
        o += f'    <circle cx="{x + w / 2:g}" cy="{mid - 8 * MM:g}" r="{1.5 * MM}" fill="{LAMP_COLOURS[lamp]}"/>\n'
    o += text(x + w / 2, y + h / 2 + 12 * MM, label, "fg", 12, "middle", 700)
    o += "  </g>\n"
    return o, Terminals(tuple(top), tuple(bottom))


def terminal_block(
    x: float, y: float, poles: int, pole_mm: float = 5.2, kind: str = "screw"
) -> tuple[str, tuple[Point, ...]]:
    """Terminal block of `poles` poles, top-left corner (x, y).

    `pole_mm` is the width of one pole (5.2 mm by default: a 2.5 mm² feed-through).

    `kind` is "screw" (a slotted screw head) or "push-in" (a wire entry and a release slot).
    Returns (svg, one wire entry point per pole, on the top edge).
    """
    _count("poles", poles)
    _positive("pole width", pole_mm)
    if kind not in TERMINAL_KINDS:
        raise ValueError(
            f"unknown terminal kind {kind!r}, expected one of {TERMINAL_KINDS}"
        )
    pw, h = pole_mm * MM, 40 * MM  # taller than the 35 mm rail it clips onto
    o = f'  <g data-brick="terminal" data-kind="{kind}" data-poles="{poles}">\n'
    pts: list[Point] = []
    for i in range(poles):
        px = x + i * pw
        cx = px + pw / 2
        o += f'    <rect class="panel" x="{px:g}" y="{y}" width="{pw:g}" height="{h}" rx="2" stroke-width="1.5"/>\n'
        r = min(pw * 0.3, 2.5 * MM)
        if kind == "screw":
            o += f'    <circle class="bg" cx="{cx:g}" cy="{y + 9 * MM:g}" r="{r:g}" stroke="#5f6b7a" stroke-width="1.5"/>\n'
            o += f'    <path class="wire" style="stroke-width:1.5" d="M{cx - r * 0.6:g} {y + 9 * MM:g} H{cx + r * 0.6:g}"/>\n'
        else:
            o += f'    <rect class="bg" x="{cx - r:g}" y="{y + 6 * MM:g}" width="{2 * r:g}" height="{2 * r:g}" rx="2" stroke="#5f6b7a" stroke-width="1.5"/>\n'
            o += f'    <rect class="mut" x="{cx - r * 0.5:g}" y="{y + 15 * MM:g}" width="{r:g}" height="{MM}" rx="1"/>\n'
        pts.append((cx, y))
    o += "  </g>\n"
    return o, tuple(pts)


def din_psu(x: float, y: float, modules: int, label: str) -> tuple[str, Outputs]:
    """DIN-mount power supply of `modules` × 18 mm (2 at least), top-left corner (x, y).

    Mains terminals (L, N) sit on the top row and the DC output (+, −) on the bottom row.
    Returns (svg, Outputs).
    """
    if modules < 2:
        raise ValueError(f"din_psu draws 2 modules at least, got {modules}")
    w, h = modules * MODULE_MM * MM, 55 * MM
    o = f'  <g data-brick="psu" data-modules="{modules}">\n'
    o += f'    <rect class="panel" x="{x}" y="{y}" width="{w}" height="{h}" rx="4" stroke-width="1.5"/>\n'
    o += text(x + w / 2, y + h / 2 - MM, label, "fg", 13, "middle", 700)
    pts: dict[str, Point] = {}
    for key, name, px, py in (
        ("line", "L", x + 7 * MM, y + 5 * MM),
        ("neutral", "N", x + 17 * MM, y + 5 * MM),
        ("plus", "+", x + w - 17 * MM, y + h - 5 * MM),
        ("minus", "−", x + w - 7 * MM, y + h - 5 * MM),
    ):
        pts[key] = (px, py)
        o += f'    <circle class="bg" cx="{px:g}" cy="{py:g}" r="{2.5 * MM}" stroke="#5f6b7a" stroke-width="1.5"/>\n'
        label_y = py + 7 * MM if py < y + h / 2 else py - 5 * MM
        o += text(px, label_y, name, "mut", 11, "middle", 700)
    o += f'    <circle fill="{LAMP_COLOURS["green"]}" cx="{x + w / 2:g}" cy="{y + h / 2 + 8 * MM:g}" r="{1.5 * MM}"/>\n'
    o += "  </g>\n"
    return o, Outputs(**pts)


def cable_duct(x: float, y: float, length_mm: float, height_mm: float = 40) -> str:
    """Slotted cable duct, `length_mm` long and `height_mm` high, top-left corner (x, y)."""
    _positive("duct length", length_mm)
    if height_mm <= 6:
        raise ValueError(f"duct height must exceed 6 mm, got {height_mm}")
    w, h = length_mm * MM, height_mm * MM
    o = f'  <g data-brick="duct" data-length-mm="{length_mm:g}">\n'
    o += f'    <rect class="panel" x="{x}" y="{y}" width="{w:g}" height="{h:g}" rx="3" stroke-width="1.5"/>\n'
    for i in range(int(length_mm // 10)):  # one slot every 10 mm
        sx = x + (i * 10 + 3) * MM
        o += f'    <rect class="grid" x="{sx:g}" y="{y + 3 * MM:g}" width="{4 * MM}" height="{h - 6 * MM:g}" rx="2"/>\n'
    o += "  </g>\n"
    return o
