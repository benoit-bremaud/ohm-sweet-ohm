"""Figures of guide 40, the rectifier diode."""

from __future__ import annotations

from elements import (
    chip,
    half_meter,
    heading,
    hookup,
    i_arrow,
    svg,
    text,
    u_arrow,
    verdict,
)

LEG = 'stroke="#aab2bd" stroke-width="4" fill="none" stroke-linecap="round"'
THIN = 'class="wire" stroke-width="1.5"'
EPOXY = "#20242b"
BAND = "#c9d0d9"


def _axial(x1: float, x2: float, y: float, h: float, cathode_right: bool = True) -> str:
    """Black moulded axial diode body from x1 to x2 (no leads), grey band on the cathode end."""
    w = x2 - x1
    bx = x2 - w * 0.22 if cathode_right else x1 + w * 0.1
    return (
        f'  <rect x="{x1}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h * 0.3:.1f}" fill="{EPOXY}"/>\n'
        f'  <rect x="{bx:.1f}" y="{y - h / 2}" width="{w * 0.12:.1f}" height="{h}" fill="{BAND}"/>\n'
    )


def _diode_part(x1: float, x2: float, y: float, cathode_right: bool) -> str:
    """Loose 1N4007 with its leads from x1 to x2, body centred."""
    c = (x1 + x2) / 2
    return f'  <path {LEG} d="M{x1} {y} H{x2}"/>\n' + _axial(
        c - 32, c + 32, y, 24, cathode_right
    )


def _sym_h(x1: float, x2: float, y: float, s: float = 1) -> str:
    """IEC diode symbol on a horizontal wire, anode on the left, cathode bar on the right."""
    c = (x1 + x2) / 2
    a, k = c - 14 * s, c + 14 * s
    return (
        f'  <path class="wire" d="M{x1} {y} H{a} M{k} {y} H{x2}"/>\n'
        f'  <path class="wire" d="M{a} {y - 14 * s} V{y + 14 * s} L{k} {y} Z M{k} {y - 14 * s} V{y + 14 * s}"/>\n'
    )


def _sym_v_up(x: float, y1: float, y2: float) -> str:
    """IEC diode symbol on a vertical wire from y1 (top) to y2, cathode bar at the top."""
    c = (y1 + y2) / 2
    return (
        f'  <path class="wire" d="M{x} {y1} V{c - 12} M{x} {c + 12} V{y2}"/>\n'
        f'  <path class="wire" d="M{x - 14} {c + 12} H{x + 14} L{x} {c - 12} Z M{x - 14} {c - 12} H{x + 14}"/>\n'
    )


def _box_v(x: float, y1: float, y2: float, w: float = 26) -> str:
    """IEC rectangle (resistor or relay coil) on a vertical wire from y1 to y2."""
    c = (y1 + y2) / 2
    return (
        f'  <path class="wire" d="M{x} {y1} V{c - 25} M{x} {c + 25} V{y2}"/>\n'
        f'  <rect class="wire" x="{x - w / 2}" y="{c - 25}" width="{w}" height="50"/>\n'
    )


def _cap_sym_v(x: float, y1: float, y2: float) -> str:
    """IEC polarised capacitor symbol on a vertical wire, + plate at the top."""
    c = (y1 + y2) / 2
    return (
        f'  <path class="wire" d="M{x} {y1} V{c - 5} M{x} {c + 5} V{y2}"/>\n'
        f'  <path class="wire" d="M{x - 16} {c - 5} H{x + 16}"/>\n'
        f'  <rect class="blkf" x="{x - 16}" y="{c + 3}" width="32" height="5"/>\n'
        + text(x - 22, c - 8, "+", "fg", 13, "end", 700)
    )


def _ground(x: float, y: float) -> str:
    return f'  <path class="wire" d="M{x} {y - 12} V{y} M{x - 16} {y} H{x + 16} M{x - 10} {y + 6} H{x + 10} M{x - 4} {y + 12} H{x + 4}"/>\n'


def _callout(
    px: float, py: float, tx: float, ty: float, label: str, anchor: str = "start"
) -> str:
    """Thin leader line from the point (px, py) to a label at (tx, ty)."""
    end = ty - 15 if ty > py else ty + 4
    return (
        f'  <path {THIN} d="M{px} {py} L{tx} {end}"/>\n  <circle class="blkf" cx="{px}" cy="{py}" r="3"/>\n'
        + text(tx, ty, label, "fg", 12, anchor, 700)
    )


ARROWS = "Courant : flèche bleue sur le fil. Tension : flèche orange à côté du composant, pointée vers la borne + (convention française)."


# ------------------------------------------------------------ presentation
def fig_symbol() -> str:
    b = heading(
        "La diode de redressement : son symbole et ses boîtiers",
        "Un clapet électrique : le courant passe de l'anode vers la cathode, jamais dans l'autre sens",
    )
    b += text(24, 100, "Symbole sur un schéma", size=15, weight=700)
    b += _sym_h(40, 260, 160, 1.3)
    b += text(150, 128, "D1", "fg", 13, "middle", 700)
    b += text(60, 196, "Anode (A)", "fg", 12, "middle", 700)
    b += text(240, 196, "Cathode (K)", "fg", 12, "middle", 700)
    b += text(40, 236, "La flèche du triangle montre le sens", "mut", 12)
    b += text(40, 252, "où le courant passe ; la barre est la", "mut", 12)
    b += text(40, 268, "cathode. Même symbole en CEI et ANSI.", "mut", 12)
    b += '  <path class="grid" d="M318 84 V330"/>\n'
    b += text(340, 100, "Boîtiers courants", size=15, weight=700)
    y = 160
    b += f'  <path {LEG} d="M350 {y} H470 M500 {y} H650"/>\n'
    b += _axial(380, 440, y, 24)
    b += _axial(530, 620, y, 40)
    for cx, head, sub in (
        (410, "DO-41 : 1N4007", "1 A, 1000 V"),
        (575, "DO-201AD : 1N5408", "3 A, 1000 V"),
    ):
        b += text(cx, y + 44, head, "fg", 12, "middle", 700) + text(
            cx, y + 60, sub, "mut", 12, "middle"
        )
    y = 262
    b += chip(410, y, "M7", 64, 32)
    b += f'  <rect x="388" y="{y - 16}" width="6" height="32" fill="{BAND}"/>\n'
    b += text(410, y + 40, "CMS SMA : M7", "fg", 12, "middle", 700)
    b += text(410, y + 56, "équivalent CMS de la 1N4007", "mut", 12, "middle")
    b += text(530, y - 6, "Bague grise ou trait", "fg", 12, weight=700)
    b += text(530, y + 10, "= côté cathode, comme", "mut", 12)
    b += text(530, y + 26, "la barre du symbole", "mut", 12)
    return svg(
        760,
        340,
        "Symbole de la diode de redressement et boîtiers courants",
        "À gauche, le symbole d'une diode, repère D1 : un triangle pointé vers une barre, sur un fil ; l'anode A est du côté du triangle, la cathode K du côté de la barre. "
        "Le triangle montre le sens où le courant passe ; le symbole est le même en norme CEI et ANSI. "
        "À droite, trois boîtiers : la 1N4007 en boîtier DO-41, corps noir avec une bague grise, 1 A et 1000 V ; la 1N5408 en boîtier DO-201AD, plus gros, 3 A et 1000 V ; "
        "l'équivalent CMS en boîtier SMA, marqué M7, avec un trait clair. La bague ou le trait repère la cathode, comme la barre du symbole.",
        b,
    )


def fig_timeline() -> str:
    b = heading(
        "Cent cinquante ans de redresseurs",
        "Du contact à cristal à la 1N4007 : la diode devient plus petite, plus robuste et moins chère",
    )
    y = 180
    b += f'  <path class="wire" d="M36 {y} H724 m-10 -7 l10 7 l-10 7"/>\n'
    events = (
        (80, "1874", "Contact redresseur", "F. Braun"),
        (195, "1904", "Valve à vide", "J. A. Fleming"),
        (310, "années 1930", "Redresseurs", "au sélénium"),
        (425, "1940", "Jonction PN", "Russell Ohl, Bell Labs"),
        (540, "années 1950", "Diodes de puissance", "au silicium"),
        (655, "aujourd'hui", "1N4007 et CMS", "quelques centimes"),
    )
    for x, year, head, sub in events:
        b += f'  <circle class="blkf" cx="{x}" cy="{y}" r="6"/>\n'
        b += text(x, y + 28, year, "blue", 13, "middle", 700)
        b += text(x, y + 47, head, "fg", 12, "middle", 700)
        b += text(x, y + 63, sub, "mut", 12, "middle")
    b += _sym_h(50, 110, 130, 0.8)
    b += '  <circle class="wire" cx="195" cy="128" r="22"/>\n  <path class="wire" d="M185 140 V120 H205 V140 M195 106 V114"/>\n'
    b += '  <rect x="288" y="112" width="44" height="34" rx="3" fill="#57534e"/>\n  <path d="M292 120 H328 M292 129 H328 M292 138 H328" stroke="#a8a29e" stroke-width="2"/>\n'
    b += text(425, 136, "P | N", "blue", 16, "middle", 700)
    b += f'  <path {LEG} d="M500 128 H580"/>\n' + _axial(510, 570, 128, 30)
    b += f'  <path {LEG} d="M620 128 H690"/>\n' + _axial(632, 678, 128, 20)
    b += text(
        36,
        290,
        "Dates des technologies : ordre de grandeur, chacune s'est répandue sur une ou deux décennies.",
        "mut",
        12,
    )
    return svg(
        760,
        312,
        "Frise chronologique de la diode de redressement, de 1874 à aujourd'hui",
        "Une flèche du temps porte six étapes. 1874 : Ferdinand Braun découvre qu'un contact entre une pointe métallique et un cristal ne conduit que dans un sens. "
        "1904 : John Ambrose Fleming brevette la valve à vide, première diode industrielle. Années 1930 : redresseurs au sélénium, empilements de plaques. "
        "1940 : Russell Ohl découvre la jonction PN dans un barreau de silicium, aux Bell Labs. Années 1950 : diodes de puissance au silicium. "
        "Aujourd'hui : la 1N4007 et ses équivalents CMS coûtent quelques centimes. Les dates des technologies sont des ordres de grandeur.",
        b,
    )


def fig_cut() -> str:
    b = heading(
        "Comment on la fabrique : vue en coupe",
        "Une puce de silicium à jonction PN, serrée entre deux pattes et noyée dans de l'époxy",
    )
    b += text(24, 100, "Boîtier DO-41 (1N4007)", size=15, weight=700)
    y = 215
    b += f'  <path {LEG} d="M40 {y} H140 M300 {y} H410"/>\n'
    b += f'  <rect x="120" y="{y - 50}" width="200" height="100" rx="30" fill="none" stroke="#6b7280" stroke-width="2" stroke-dasharray="6 5"/>\n'
    b += f'  <rect x="276" y="{y - 50}" width="22" height="100" fill="none" stroke="#9ca3af" stroke-width="2" stroke-dasharray="6 5"/>\n'
    for x, sign in ((140, 1), (300, -1)):
        x0 = x if sign > 0 else x - 60
        b += f'  <path d="M{x0} {y - 3} H{x0 + 60} V{y + 3} H{x0} Z" fill="#b87333"/>\n'
        hx = x + 54 if sign > 0 else x - 60
        b += f'  <rect x="{hx}" y="{y - 26}" width="6" height="52" fill="#b87333"/>\n'
    b += f'  <path d="M200 {y - 28} H240 V{y + 28} H200 Z" fill="#cbd5e1" opacity="0.7"/>\n'
    b += f'  <rect x="206" y="{y - 22}" width="28" height="44" fill="#475569"/>\n'
    b += f'  <path d="M220 {y - 22} V{y + 22}" stroke="#93c5fd" stroke-width="2" stroke-dasharray="3 3"/>\n'
    b += _callout(220, y - 22, 220, 126, "Puce de silicium (jonction PN)", "middle")
    b += _callout(196, y + 20, 150, 300, "Têtes de clou en cuivre", "middle")
    b += _callout(236, y + 26, 290, 320, "Passivation (verre ou résine)", "middle")
    b += _callout(132, y - 40, 60, 144, "Corps en époxy moulé")
    b += _callout(290, y - 46, 345, 144, "Bague = cathode")
    b += '  <path class="grid" d="M440 84 V360"/>\n'
    b += text(460, 100, "La puce (coupe)", size=15, weight=700)
    x0, w = 490, 110
    layers = (
        (150, 12, "#9ca3af", "Métal (anode)"),
        (162, 26, "#f9a8d4", "Silicium P+"),
        (188, 52, "#93c5fd", "Silicium N peu dopé"),
        (240, 26, "#3b82f6", "Silicium N+"),
        (266, 12, "#9ca3af", "Métal (cathode)"),
    )
    for top, h, col, label in layers:
        b += f'  <rect x="{x0}" y="{top}" width="{w}" height="{h}" fill="{col}" stroke="#6b7280" stroke-width="0.8"/>\n'
        b += text(x0 + w + 12, top + h / 2 + 4, label, "fg", 12, weight=700)
    b += f'  <path d="M{x0} 188 H{x0 + w}" stroke="#1f2933" stroke-width="2.5"/>\n'
    b += text(x0 - 20, 192, "jonction", "blue", 12, "end", 700)
    for xs in (x0 - 14, x0 + w):
        b += f'  <rect x="{xs}" y="162" width="14" height="104" fill="#cbd5e1" opacity="0.8"/>\n'
    b += text(x0 + w / 2, 306, "La couche N épaisse et peu dopée", "mut", 12, "middle")
    b += text(x0 + w / 2, 322, "tient les 1000 V en inverse.", "mut", 12, "middle")
    b += text(
        24, 382, "Pas à l'échelle : la puce mesure environ 1 mm de côté.", "mut", 12
    )
    return svg(
        760,
        400,
        "Vue en coupe d'une diode 1N4007 en boîtier DO-41 et de sa puce",
        "À gauche, une diode 1N4007 en boîtier DO-41 ouverte : chaque patte en cuivre se termine par une tête de clou qui serre une petite puce de silicium à jonction PN ; "
        "une passivation, en verre ou en résine, entoure la puce ; un corps en époxy moulé, en pointillés, enveloppe le tout ; une bague repère la cathode. "
        "À droite, la coupe de la puce, de haut en bas : métal de l'anode, silicium P+, une épaisse couche de silicium N peu dopé, silicium N+, métal de la cathode ; "
        "la jonction est entre P+ et N ; la passivation protège les flancs. La couche N épaisse et peu dopée tient les 1000 V en inverse. "
        "Pas à l'échelle : la puce mesure environ 1 mm de côté.",
        b,
    )


def fig_uses() -> str:
    b = heading(
        "À quoi elle sert : deux montages de base",
        "Redresser une tension alternative, protéger un transistor de la surtension d'une bobine",
    )
    b += text(24, 100, "Redresser (simple alternance)", size=15, weight=700)
    top, bot = 140, 300
    b += '  <circle class="wire" cx="60" cy="220" r="22"/>\n  <path class="wire" d="M48 220 q6 -10 12 0 t12 0"/>\n'
    b += f'  <path class="wire" d="M60 198 V{top} H100 M60 242 V{bot} H330"/>\n'
    b += text(52, 270, "12 V ~", "fg", 13, "end", 700)
    b += _sym_h(100, 200, top)
    b += text(150, top - 22, "D1", "fg", 13, "middle", 700)
    b += f'  <path class="wire" d="M200 {top} H330"/>\n'
    b += _cap_sym_v(240, top, bot)
    b += text(262, 226, "C", "fg", 13, weight=700)
    b += _box_v(330, top, bot)
    b += text(350, 226, "R", "fg", 13, weight=700)
    b += f'  <circle class="blkf" cx="240" cy="{top}" r="4"/><circle class="blkf" cx="240" cy="{bot}" r="4"/>\n'
    b += i_arrow(330, 168, "I")
    b += u_arrow(372, 260, 180, "Us", "start")
    b += text(30, 330, "D1 ne laisse passer que les alternances positives ;", "mut", 12)
    b += text(
        30,
        346,
        "C comble les creux. Us ≈ 12 × 1,41 − 0,8 ≈ 16 V à faible charge.",
        "mut",
        12,
    )
    b += '  <path class="grid" d="M420 84 V360"/>\n'
    b += text(440, 100, "Roue libre sur un relais", size=15, weight=700)
    x, xd = 520, 600
    b += text(x, 124, "+12 V", "fg", 13, "middle", 700)
    b += f'  <path class="wire" d="M{x} 130 V140 H{xd} M{x} 250 H{xd}"/>\n'
    b += _box_v(x, 140, 250, 34)
    b += text(x - 26, 200, "Bobine", "fg", 12, "end", 700)
    b += _sym_v_up(xd, 140, 250)
    b += text(xd + 20, 200, "D1", "fg", 13, weight=700)
    b += f'  <circle class="blkf" cx="{x}" cy="140" r="4"/><circle class="blkf" cx="{x}" cy="250" r="4"/>\n'
    b += f'  <path class="wire" d="M{x} 250 V272"/>\n'
    b += f'  <path class="wire" d="M{x - 12} 276 V304 M{x - 12} 282 L{x} 272 M{x - 12} 298 L{x} 308 M{x - 36} 290 H{x - 12}"/>\n'
    b += f'  <path class="blkf" d="M{x} 308 L{x - 9} 305 L{x - 4} 299 Z"/>\n'
    b += text(x - 40, 284, "T", "fg", 13, "end", 700)
    b += text(x + 14, 296, "transistor bloqué", "mut", 12)
    b += _ground(x, 320)
    b += i_arrow(x, 154, "I")
    b += i_arrow(xd, 226, "I", up=True, side="right")
    b += text(
        440, 346, "À la coupure, le courant de la bobine tourne dans D1", "mut", 12
    )
    b += text(440, 362, "au lieu de créer une surtension qui tuerait T.", "mut", 12)
    b += text(24, 392, ARROWS, "mut", 12)
    return svg(
        760,
        410,
        "Deux montages de base : redresser une tension alternative et protéger le transistor d'un relais",
        "Convention française : le courant est une petite flèche bleue sur le fil, la tension une flèche orange à côté du composant, pointée vers sa borne positive. "
        "À gauche, un redresseur simple alternance : une source de 12 V alternatifs alimente la diode D1, suivie d'un condensateur de filtrage C et d'une résistance de charge R ; "
        "le courant I descend dans R ; la tension Us aux bornes de R a sa pointe vers le haut. D1 ne laisse passer que les alternances positives, C comble les creux ; "
        "à faible charge, Us vaut environ 12 × 1,41 moins 0,8, soit 16 V. "
        "À droite, une diode de roue libre D1 en parallèle sur la bobine d'un relais alimenté en +12 V et commandé par un transistor T, cathode côté +12 V. "
        "À la coupure du transistor, le courant I de la bobine continue de circuler : il descend dans la bobine et remonte par D1, au lieu de créer une surtension qui détruirait T.",
        b,
    )


# ------------------------------------------------------------ troubleshooting
def _two_way(
    title: str,
    subtitle: str,
    readings: tuple[str, str],
    verdicts: tuple[tuple[str, str, str], tuple[str, str, str]],
) -> str:
    """Two diode-mode measurements side by side: red on the anode, then probes reversed."""
    b = heading(title, subtitle)
    b += '  <path class="grid" d="M380 84 V500"/>\n'
    for x0, cathode_right, lcd, (head, sub, cls), name, notes in (
        (
            0,
            True,
            readings[0],
            verdicts[0],
            "Pointe rouge sur l'anode",
            ("sens direct :", "la jonction doit", "conduire"),
        ),
        (
            380,
            False,
            readings[1],
            verdicts[1],
            "Pointes inversées",
            ("sens inverse :", "la jonction doit", "bloquer"),
        ),
    ):
        o, v, com = half_meter(x0, "DIODE", lcd, "V", name, notes)
        y = 260
        a, k = x0 + 230, x0 + 350
        b += o + _diode_part(a, k, y, cathode_right)
        b += text(a, y - 26, "A" if cathode_right else "K", "fg", 12, "middle", 700)
        b += text(k, y - 26, "K" if cathode_right else "A", "fg", 12, "middle", 700)
        b += hookup(v, com, (a + 6, y), (k - 6, y))
        b += verdict(x0 + 190, 478, head, sub, cls)
    return b


def fig_forward_reverse() -> str:
    b = _two_way(
        "Diode saine : une tension dans un sens, « OL » dans l'autre",
        "Mode diode, cordon rouge dans la douille VΩ, diode hors circuit ou une patte levée",
        ("0.562", "OL"),
        (
            ("✓ 0,5 à 0,7 V : jonction saine", "au silicium, à environ 1 mA", "ok"),
            ("✓ OL : la jonction bloque", "pas de fuite visible", "ok"),
        ),
    )
    return svg(
        760,
        520,
        "Contrôle d'une diode 1N4007 au mode diode, dans les deux sens",
        "Deux mesures côte à côte sur une 1N4007 hors circuit, multimètre sur le mode diode. "
        "À gauche, pointe rouge sur l'anode, pointe noire sur la cathode repérée par la bague : 0,562 V, la jonction conduit, diode saine. "
        "À droite, pointes inversées, rouge sur la cathode : OL, la jonction bloque. "
        "Une diode saine lit 0,5 à 0,7 V dans le sens direct et OL dans le sens inverse.",
        b,
    )


def fig_shorted() -> str:
    b = _two_way(
        "Diode claquée : presque 0 V dans les deux sens",
        "Même mesure, même diode retournée : un court-circuit ne connaît plus de sens",
        ("0.003", "0.003"),
        (
            ("✗ 0,003 V : court-circuit", "attendu : 0,5 à 0,7 V", "no"),
            ("✗ 0,003 V : court-circuit", "attendu : OL", "no"),
        ),
    )
    return svg(
        760,
        520,
        "Diode 1N4007 en court-circuit au mode diode",
        "Deux mesures côte à côte sur une 1N4007 hors circuit, multimètre sur le mode diode. "
        "À gauche, pointe rouge sur l'anode : 0,003 V au lieu de 0,5 à 0,7 V. "
        "À droite, pointes inversées : encore 0,003 V au lieu de OL. "
        "Une lecture proche de zéro dans les deux sens signale une diode en court-circuit, souvent accompagnée du bip.",
        b,
    )


FIGURES = {
    "symbole-et-boitiers": (fig_symbol, []),
    "frise": (fig_timeline, []),
    "coupe": (fig_cut, []),
    "deux-montages": (fig_uses, []),
    "mode-diode": (fig_forward_reverse, ["DIODE", "DIODE"]),
    "diode-en-court-circuit": (fig_shorted, ["DIODE", "DIODE"]),
}
