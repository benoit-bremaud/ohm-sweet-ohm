"""Figures of guide 10, the resistor."""

from __future__ import annotations

from elements import (
    BAND_COLOURS,
    BAND_WIDTH,
    BLUE,
    NODE_A,
    NODE_B,
    TAN,
    band_offsets,
    bands,
    bench_supply,
    box,
    chip,
    clip,
    lead,
    meter,
    power_resistor,
    probe,
    res_h,
    res_v,
    side_hookup,
    svg,
    text,
)

YA, YB = NODE_A[1], NODE_B[1]
LEG = 'stroke="#aab2bd" stroke-width="4" fill="none" stroke-linecap="round"'
BOARD = "#1f7a4d"
CHARRED = ("#1c1917", "#0c0a09")


def _heading(title: str, subtitle: str) -> str:
    return text(24, 38, title, size=20, weight=700) + text(24, 60, subtitle, "mut", 14)


# ---------------------------------------------------------------- figure 1
def _banded(
    y: int, names: tuple[str, ...], labels: tuple[str, ...], body: tuple[str, str]
) -> str:
    """Large axial resistor with one label under each band."""
    x1, x2 = 110, 330
    o = f'  <path {LEG} d="M50 {y} H{x1} M{x2} {y} H390"/>\n'
    o += res_h(x1, x2, y, 48, bands(*names), body)
    for off, label in zip(band_offsets(len(names)), labels, strict=True):
        cx = x1 + (x2 - x1) * (off + BAND_WIDTH / 2)
        o += f'  <path class="wire" d="M{cx:.1f} {y + 27} v8" stroke-width="1.5"/>\n'
        o += text(round(cx, 1), y + 50, label, "fg", 13, "middle", 700)
    return o


def fig_read() -> str:
    b = _heading(
        "Lire la valeur : anneaux de couleur et marquage CMS",
        "Toujours lire la valeur attendue avant de mesurer : c'est elle qui donne le calibre et le verdict",
    )
    b += '  <path class="grid" d="M440 84 V452"/>\n'
    b += text(24, 96, "Résistance à anneaux", size=15, weight=700)
    b += text(24, 116, "4 anneaux : 2 chiffres, multiplicateur, tolérance", "mut", 12)
    b += _banded(
        152, ("brown", "black", "orange", "gold"), ("1", "0", "× 1 000", "± 5 %"), TAN
    )
    b += text(110, 224, "10 × 1 000 = 10 kΩ à ± 5 %", "blue", 13, weight=700)
    b += text(24, 254, "5 anneaux : 3 chiffres, multiplicateur, tolérance", "mut", 12)
    b += _banded(
        290,
        ("yellow", "violet", "black", "red", "brown"),
        ("4", "7", "0", "× 100", "± 1 %"),
        BLUE,
    )
    b += text(110, 362, "470 × 100 = 47 kΩ à ± 1 %", "blue", 13, weight=700)
    # digit of each colour
    digits = list(BAND_COLOURS)[:10]
    for i, name in enumerate(digits):
        x = 24 + 40 * i
        ink = "#1f2933" if name in ("yellow", "white", "orange", "grey") else "#ffffff"
        b += f'  <rect x="{x}" y="386" width="36" height="24" rx="4" fill="{BAND_COLOURS[name]}" stroke="#8b949e"/>\n'
        b += f'  <text x="{x + 18}" y="403" font-size="13" font-weight="700" text-anchor="middle" fill="{ink}">{i}</text>\n'
    for x, name, label in (
        (24, "gold", "or : × 0,1 ou ± 5 %"),
        (224, "silver", "argent : × 0,01 ou ± 10 %"),
    ):
        b += f'  <rect x="{x}" y="424" width="20" height="16" rx="3" fill="{BAND_COLOURS[name]}" stroke="#8b949e"/>\n'
        b += text(x + 28, 437, label, "fg", 12)
    b += text(
        24,
        478,
        "L'anneau de tolérance est à l'écart des autres : commencer la lecture par l'autre bout. "
        "Tolérance : marron ± 1 %, rouge ± 2 %.",
        "mut",
        12,
    )
    # chip markings
    b += text(460, 96, "Résistance CMS, marquage imprimé", size=15, weight=700)
    for i, (marking, value, how) in enumerate(
        (
            ("103", "10 × 10³ = 10 kΩ", "2 chiffres puis le nombre de zéros"),
            ("4702", "470 × 10² = 47 kΩ", "4 chiffres : séries à 1 %"),
            ("4R7", "4,7 Ω", "R à la place de la virgule"),
            ("01C", "100 × 100 = 10 kΩ", "EIA-96 : 01 → 100, C → × 100"),
            ("0", "cavalier 0 Ω", "un pont, pas une résistance"),
        )
    ):
        y = 136 + 62 * i
        b += chip(492, y, marking, 64, 32)
        b += text(538, y - 3, value, "blue", 13, weight=700)
        b += text(538, y + 14, how, "mut", 12)
    b += text(460, 436, "Boîtier 0402 et plus petit : souvent aucun", "mut", 12)
    b += text(460, 452, "marquage, lire le schéma ou mesurer.", "mut", 12)
    return svg(
        760,
        496,
        "Lire la valeur d'une résistance : anneaux de couleur et marquage CMS",
        "À gauche, deux résistances à anneaux. Quatre anneaux marron, noir, orange, or : 1, 0, multiplicateur 1 000, tolérance 5 %, soit 10 kΩ. "
        "Cinq anneaux jaune, violet, noir, rouge, marron sur un corps bleu : 4, 7, 0, multiplicateur 100, tolérance 1 %, soit 47 kΩ. "
        "Chiffre de chaque couleur : noir 0, marron 1, rouge 2, orange 3, jaune 4, vert 5, bleu 6, violet 7, gris 8, blanc 9 ; "
        "or : multiplicateur 0,1 ou tolérance 5 % ; argent : multiplicateur 0,01 ou tolérance 10 %. "
        "À droite, cinq résistances CMS : 103 vaut 10 kΩ, 4702 vaut 47 kΩ, 4R7 vaut 4,7 Ω, 01C vaut 10 kΩ en code EIA-96, 0 est un cavalier 0 Ω.",
        b,
    )


# ---------------------------------------------------------------- figure 2
def _pad(x: float, y: float) -> str:
    return (
        f'  <circle cx="{x}" cy="{y}" r="9" fill="#d4a017"/>'
        f'<circle cx="{x}" cy="{y}" r="5" fill="#c9d0d9"/>\n'
    )


def _axial_tile(cx: float, cy: float, colours: list[str], body, halo: str) -> str:
    o = halo
    o += f'  <path {LEG} d="M{cx - 50} {cy} H{cx + 50}"/>\n'
    o += _pad(cx - 50, cy) + _pad(cx + 50, cy)
    return o + res_h(cx - 34, cx + 34, cy, 24, colours, body)


def _joint(x: float, y: float, cracked: bool) -> str:
    """Solder joint of a through-hole lead seen from above."""
    o = f'  <circle cx="{x}" cy="{y}" r="24" fill="#d4a017"/>\n'
    o += f'  <circle cx="{x}" cy="{y}" r="20" fill="#c9d0d9" stroke="#8b949e"/>\n'
    if cracked:
        o += f'  <circle cx="{x}" cy="{y}" r="11" fill="none" stroke="#20242b" stroke-width="3"/>\n'
    else:
        o += f'  <path d="M{x - 12} {y - 8} a14 14 0 0 1 12 -8" stroke="#ffffff" stroke-opacity="0.7" stroke-width="2.5" fill="none" stroke-linecap="round"/>\n'
    return o + f'  <circle cx="{x}" cy="{y}" r="6" fill="#8b949e" stroke="#5f6b7a"/>\n'


def fig_clues() -> str:
    b = _heading(
        "Indices visuels : ce que la résistance montre avant toute mesure",
        "Carte hors tension et déchargée, loupe et bon éclairage",
    )
    grey = ["#2a2522"] * 4
    tiles = (
        (
            "Saine",
            ("anneaux nets,", "vernis intact"),
            ("warn", "peut être ouverte", "quand même : mesurer"),
        ),
        (
            "Brunie",
            ("a chauffé longtemps,", "carte roussie dessous"),
            ("warn", "mesurer, puis chercher", "pourquoi elle chauffe"),
        ),
        (
            "Carbonisée",
            ("corps noirci ou fendu,", "anneaux illisibles"),
            ("no", "ouverte : chercher le", "court-circuit en aval"),
        ),
        (
            "CMS fissurée",
            ("trait fin en travers,", "carte qui a fléchi"),
            ("no", "ouverte ou", "intermittente"),
        ),
        (
            "Soudure fissurée",
            ("anneau sombre", "autour de la patte"),
            ("no", "panne intermittente :", "refaire la soudure"),
        ),
    )
    for i, (name, look, (cls, v1, v2)) in enumerate(tiles):
        x0 = 24 + 144 * i
        cx, cy = x0 + 68, 144
        b += f'  <rect x="{x0}" y="84" width="136" height="120" rx="6" fill="{BOARD}"/>\n'
        if i == 0:
            b += _axial_tile(cx, cy, bands("brown", "black", "orange", "gold"), TAN, "")
        elif i == 1:
            halo = f'  <ellipse cx="{cx}" cy="{cy}" rx="52" ry="30" fill="#4a2c0f" fill-opacity="0.6"/>\n'
            b += _axial_tile(
                cx,
                cy,
                bands("brown", "black", "orange", "gold"),
                ("#b08a5a", "#6b4f2a"),
                halo,
            )
            b += f'  <ellipse cx="{cx}" cy="{cy}" rx="20" ry="11" fill="#3b2208" fill-opacity="0.5"/>\n'
        elif i == 2:
            halo = f'  <ellipse cx="{cx}" cy="{cy}" rx="56" ry="34" fill="#0c0a09" fill-opacity="0.65"/>\n'
            b += _axial_tile(cx, cy, grey, CHARRED, halo)
            b += f'  <path d="M{cx - 6} {cy - 12} l5 7 l-6 5 l7 6 l-4 6" stroke="#a8a29e" stroke-width="1.8" fill="none" stroke-linejoin="round"/>\n'
        elif i == 3:
            for px in (cx - 28, cx + 28):
                b += f'  <rect x="{px - 11}" y="{cy - 20}" width="22" height="40" rx="2" fill="#d4a017"/>\n'
            b += chip(cx, cy, "103", 60, 30)
            b += f'  <path d="M{cx - 14} {cy - 15} l3 8 l-4 6 l4 7 l-2 9" stroke="#f8fafc" stroke-width="1.6" fill="none" stroke-linejoin="round"/>\n'
        else:
            b += _joint(cx - 34, cy - 8, False) + _joint(cx + 34, cy - 8, True)
            b += f'  <text x="{cx - 34}" y="196" font-size="10" text-anchor="middle" fill="#ffffff">saine</text>\n'
            b += f'  <text x="{cx + 34}" y="196" font-size="10" text-anchor="middle" fill="#ffffff">fissurée</text>\n'
        b += text(cx, 228, name, "fg", 14, "middle", 700)
        for j, line in enumerate(look):
            b += text(cx, 248 + 16 * j, line, "mut", 12, "middle")
        b += text(cx, 290, v1, cls, 12, "middle", 700)
        b += text(cx, 306, v2, cls, 12, "middle", 700)
    b += text(
        24,
        338,
        "L'odeur de brûlé et une trace de suie sur le composant voisin comptent aussi. L'aspect oriente, la mesure tranche.",
        "mut",
        12,
    )
    return svg(
        760,
        356,
        "Indices visuels d'une résistance en défaut",
        "Cinq vues de résistances sur une carte. Saine : anneaux nets et vernis intact, mais elle peut être ouverte quand même, il faut mesurer. "
        "Brunie : elle a chauffé longtemps, la carte est roussie dessous ; mesurer puis chercher pourquoi elle chauffe. "
        "Carbonisée : corps noirci ou fendu, anneaux illisibles ; elle est ouverte, chercher le court-circuit en aval. "
        "Résistance CMS fissurée : un trait fin en travers du corps après une flexion de la carte ; ouverte ou intermittente. "
        "Soudure fissurée : un anneau sombre autour de la patte, comparé à une soudure saine ; panne intermittente, refaire la soudure.",
        b,
    )


# ---------------------------------------------------------------- figure 3
def fig_out() -> str:
    b = _heading(
        "Hors circuit : les deux erreurs qui faussent la lecture",
        "Composant sorti de la carte ou une patte levée, valeur attendue lue avant de mesurer",
    )
    b += '  <path class="grid" d="M380 84 V516"/>\n'

    def half(x0, title, sel, lcd, unit, part, notes, fingers, verdict) -> str:
        o = text(x0 + 20, 100, title, size=15, weight=700)
        m, (_, com, v) = meter(x0 + 24, 116, 0.9, sel, lcd, unit)
        o += m
        for i, line in enumerate(notes):
            o += text(x0 + 205, 138 + 16 * i, line, "mut", 12)
        y = 214
        o += f'  <path {LEG} d="M{x0 + 214} {y} H{x0 + 346}"/>\n' + part(x0, y)
        if fingers:
            for fx in (x0 + 222, x0 + 338):
                o += f'  <ellipse cx="{fx}" cy="{y - 4}" rx="13" ry="21" fill="#f2c6a0" stroke="#c99a73"/>\n'
                o += f'  <path d="M{fx - 7} {y - 16} a8 7 0 0 1 14 0" stroke="#c99a73" stroke-width="1.5" fill="#fbe3cf"/>\n'
        # red lead inside, black lead outside: the cables do not cross
        p, (ex, ey) = probe(x0 + 222, y, -0.3, 0.95, True)
        o += (
            lead(
                v,
                f"V400 C{v[0]:.1f} 436 {ex:.1f} 440 {ex:.1f} 380 L{ex:.1f} {ey:.1f}",
                True,
            )
            + p
        )
        p, (ex, ey) = probe(x0 + 338, y, 0.3, 0.95, False)
        o += (
            lead(
                com,
                f"V404 C{com[0]:.1f} 466 {ex:.1f} 476 {ex:.1f} 390 L{ex:.1f} {ey:.1f}",
                False,
            )
            + p
        )
        o += text(x0 + 190, 492, verdict[0], "no", 14, "middle", 700)
        o += text(x0 + 190, 510, verdict[1], "mut", 12, "middle")
        return o

    b += half(
        0,
        "Sous 10 Ω : compter les cordons",
        "200",
        "0.8",
        "Ω",
        lambda x0, y: power_resistor(x0 + 240, x0 + 320, y, "0,47 Ω"),
        ("Pointes en court-circuit :", "0,3 Ω, la résistance", "des cordons."),
        False,
        (
            "✗ 0,8 Ω lus pour 0,47 Ω",
            "retrancher les 0,3 Ω des cordons, ou touche REL : 0,5 Ω",
        ),
    )
    b += half(
        380,
        "Fortes valeurs : pas les doigts",
        "2M",
        "0.833",
        "MΩ",
        lambda x0, y: res_h(
            x0 + 240, x0 + 320, y, 28, bands("brown", "black", "green", "gold")
        ),
        (
            "Deux doigts sur les pointes :",
            "le corps, ici 5 MΩ,",
            "se met en parallèle.",
        ),
        True,
        (
            "✗ 0,83 MΩ lus pour 1 MΩ",
            "ne toucher qu'une pointe, ou utiliser des pinces : 1,00 MΩ",
        ),
    )
    return svg(
        760,
        530,
        "Mesure hors circuit : résistance des cordons et doigts sur les pointes",
        "Deux multimètres mesurent une résistance sortie de la carte, une pointe sur chaque patte. "
        "À gauche, sélecteur sur le calibre 200 Ω, résistance de 0,47 Ω : l'appareil lit 0,8 Ω, car les cordons ajoutent 0,3 Ω ; "
        "il faut retrancher la valeur lue pointes en court-circuit ou utiliser la touche REL. "
        "À droite, sélecteur sur le calibre 2 MΩ, résistance de 1 MΩ tenue avec un doigt sur chaque pointe : l'appareil lit 0,833 MΩ, "
        "car le corps se met en parallèle ; il ne faut toucher qu'une pointe ou utiliser des pinces.",
        b,
    )


# ---------------------------------------------------------------- figure 4
def fig_in() -> str:
    b = _heading(
        "En circuit : une lecture au-dessus de la nominale condamne la résistance",
        "Sélecteur sur Ω, calibre 200 kΩ : R1 est marquée 100 kΩ ± 5 %, l'appareil lit 148,3 kΩ",
    )
    m, jacks = meter(30, 80, 1, "200k", "148.3", "kΩ")
    b += m
    b += f'  <path class="wire" d="M300 {YA} H545 V165 M300 {YB} H545 V245"/>\n'
    b += res_v(300, YA, YB, colours=bands("brown", "black", "yellow", "gold"))
    b += f'  <circle class="fg" cx="300" cy="{YA}" r="5"/><circle class="fg" cx="300" cy="{YB}" r="5"/>\n'
    b += text(322, 196, "R1 · 100 kΩ", "blue", 13, weight=700)
    b += text(322, 214, "mesurée", "blue", 12)
    b += box(480, 165, 130, 80, "Reste du circuit", ("chemins parallèles", "inconnus"))
    b += text(626, 190, "Un chemin parallèle", "mut", 12)
    b += text(626, 206, "ne peut que faire", "mut", 12)
    b += text(626, 222, "baisser la lecture.", "mut", 12)
    b += side_hookup(jacks.v, jacks.com, polarity=False)
    b += text(300, 358, "Que vaut la lecture stabilisée ?", size=14, weight=700)
    b += '  <rect x="300" y="368" width="240" height="24" rx="5" fill="#f59e0b"/>\n'
    b += '  <rect x="540" y="368" width="60" height="24" fill="#16a34a"/>\n'
    b += '  <rect x="600" y="368" width="140" height="24" rx="5" fill="#dc2626"/>\n'
    b += '  <text x="670" y="385" font-size="12" font-weight="700" text-anchor="middle" fill="#ffffff">lecture ici : 148 kΩ</text>\n'
    b += text(300, 410, "En dessous de 95 kΩ", size=13, weight=700)
    b += text(300, 426, "rien de prouvé : lever une patte", "mut", 12)
    b += text(570, 410, "95 à 105 kΩ", size=13, anchor="middle", weight=700)
    b += text(570, 426, "probablement saine", "mut", 12, "middle")
    b += text(740, 410, "Au-dessus", size=13, anchor="end", weight=700)
    b += text(740, 426, "défectueuse", "mut", 12, "end")
    b += text(
        24,
        458,
        "Conditions : carte hors tension, nœud déchargé, pointes sur les pattes propres, lecture stable et retrouvée pointes inversées.",
        "mut",
        12,
    )
    return svg(
        760,
        476,
        "Mesure en circuit : une lecture au-dessus de la valeur nominale est concluante",
        "Un multimètre, sélecteur sur ohms calibre 200 kΩ, a ses pointes sur les deux pattes d'une résistance R1 soudée, marquée 100 kΩ à 5 %. "
        "Le reste du circuit relie les mêmes nœuds par des chemins parallèles inconnus, qui ne peuvent que faire baisser la lecture. "
        "L'appareil lit 148,3 kΩ, au-dessus de 105 kΩ : la résistance est défectueuse. "
        "Échelle de lecture : en dessous de 95 kΩ, rien de prouvé, lever une patte ; de 95 à 105 kΩ, probablement saine ; au-dessus, défectueuse.",
        b,
    )


# ---------------------------------------------------------------- figure 5
def fig_drop() -> str:
    b = _heading(
        "Sous tension : la chute de tension donne le courant",
        "Sélecteur sur V continu, pointes sur les deux pattes de la résistance série, carte sur alimentation limitée",
    )
    m, (_, com, v) = meter(30, 80, 1, "VDC", "2.35", "V")
    b += m
    b += text(300, 100, "I = U / R = 2,35 V / 10 Ω = 235 mA", "blue", 15, weight=700)
    b += text(
        300, 124, "Attendu sur ce rail : 50 mA. La charge consomme trop.", "fg", 13
    )
    b += text(
        300,
        146,
        "P = U × I = 0,55 W dans une résistance de 0,25 W :",
        "no",
        13,
        weight=700,
    )
    b += text(
        300, 164, "elle surchauffe : couper dès la lecture faite.", "no", 13, weight=700
    )
    y = 250
    b += box(300, y - 40, 90, 80, "Alim. 12 V", ("limitée", "à 300 mA"))
    b += box(640, y - 40, 90, 80, "Charge", ("en défaut",))
    b += f'  <path class="wire" d="M390 {y} H470 M550 {y} H640"/>\n'
    b += res_h(470, 550, y, 28, bands("brown", "black", "black", "gold"))
    b += text(510, y - 24, "R = 10 Ω · 0,25 W", "fg", 13, "middle", 700)
    b += f'  <path class="flow fb" d="M398 {y - 9} H458 M562 {y - 9} H632"/>\n'
    b += text(428, y - 18, "I →", "blue", 12, "middle", 700)
    b += text(597, y - 18, "I →", "blue", 12, "middle", 700)
    p, e = probe(460, y + 2, -0.4, 0.92, True)
    b += lead(v, f"V394 C165 430 {e[0]:.1f} 440 {e[0]:.1f} {e[1]:.1f}", True) + p
    p, e = probe(560, y + 2, 0.4, 0.92, False)
    b += lead(com, f"V398 C120 462 {e[0]:.1f} 470 {e[0]:.1f} {e[1]:.1f}", False) + p
    b += text(444, y + 22, "+", "no", 16, "end", 700)
    b += text(578, y + 22, "−", "fg", 16, weight=700)
    b += text(612, 340, "Remplacer la résistance", "mut", 12)
    b += text(612, 356, "sans réparer l'aval,", "mut", 12)
    b += text(612, 372, "c'est la rebrûler.", "mut", 12)
    return svg(
        760,
        470,
        "Mesurer la chute de tension aux bornes d'une résistance pour connaître le courant",
        "Un multimètre, sélecteur sur volts continus, a sa pointe rouge côté alimentation et sa pointe noire côté charge d'une résistance série de 10 Ω, 0,25 W. "
        "La carte est alimentée en 12 V par une alimentation limitée à 300 mA. L'appareil lit 2,35 V : le courant vaut 2,35 V divisé par 10 Ω, soit 235 mA, "
        "alors que 50 mA sont attendus. La résistance dissipe 0,55 W, plus du double de sa puissance : elle surchauffe, il faut couper dès la lecture faite. "
        "Le défaut est dans la charge, en aval.",
        b,
    )


# ---------------------------------------------------------------- figure 6
def fig_kelvin() -> str:
    b = _heading(
        "Mesure 4 fils (Kelvin) : une faible valeur sans l'erreur des cordons",
        "Résistance sortie du circuit ; alimentation limitée à 1 A, multimètre sur V continu",
    )
    s, minus, plus = bench_supply(150, 84, "0.35", "1.000", "CC")
    b += s
    y = 322
    b += f'  <path {LEG} d="M118 {y} H195 M335 {y} H412"/>\n'
    b += power_resistor(195, 335, y, "0,1 Ω · 5 W", 34)
    b += f'  <path class="blk" stroke-width="4" fill="none" stroke-linecap="round" d="M{minus[0]} {minus[1]} C{minus[0]} 268 135 262 135 {y - 12}"/>\n'
    b += f'  <path stroke="#dc2626" stroke-width="4" fill="none" stroke-linecap="round" d="M{plus[0]} {plus[1]} C{plus[0]} 268 395 262 395 {y - 12}"/>\n'
    b += clip(135, y, False) + clip(395, y, True)
    b += f'  <path class="flow fa" d="M380 {y - 10} H346 M184 {y - 10} H150"/>\n'
    b += text(265, y - 26, "← I = 1 A", "amber", 12, "middle", 700)
    m, (_, com, v) = meter(202, 378, 0.7, "VDC", "0.100", "V")
    b += m
    p, (ex, ey) = probe(178, y + 2, -0.5, 0.87, False)
    b += (
        lead(
            com,
            f"V596 C{com[0]:.1f} 626 96 630 96 548 V446 C96 412 118 {ey + 22:.1f} {ex:.1f} {ey:.1f}",
            False,
        )
        + p
    )
    p, (ex, ey) = probe(352, y + 2, 0.5, 0.87, True)
    b += (
        lead(
            v,
            f"V596 C{v[0]:.1f} 626 434 630 434 548 V446 C434 412 412 {ey + 22:.1f} {ex:.1f} {ey:.1f}",
            True,
        )
        + p
    )
    b += text(360, y + 26, "+", "no", 16, weight=700)
    b += text(170, y + 26, "−", "fg", 16, "end", 700)
    for i, (num, line, sub) in enumerate(
        (
            (
                "1",
                "Forcer un courant connu",
                "limite réglée à 1,000 A, voyant CC allumé",
            ),
            (
                "2",
                "Lire la tension sur les pattes",
                "pointes entre les pinces, au ras du corps",
            ),
            ("3", "Calculer R = U / I", "0,100 V / 1,000 A = 0,100 Ω"),
        )
    ):
        yy = 112 + 50 * i
        b += f'  <circle class="blue" cx="482" cy="{yy - 4}" r="10"/>\n'
        b += f'  <text x="482" y="{yy}" font-size="12" font-weight="700" text-anchor="middle" fill="#ffffff">{num}</text>\n'
        b += text(500, yy, line, "fg", 14, weight=700)
        b += text(
            500,
            yy + 18,
            sub,
            "blue" if i == 2 else "mut",
            12,
            weight=700 if i == 2 else None,
        )
    b += '  <rect class="panel" x="466" y="262" width="274" height="126" rx="8" stroke-width="1.5"/>\n'
    b += text(480, 286, "Pourquoi 4 fils ?", size=13, weight=700)
    for i, line in enumerate(
        (
            "Le courant passe par les pinces.",
            "Le voltmètre ne prélève presque rien :",
            "ses cordons et ses contacts ne",
            "faussent pas la tension lue.",
            "En 2 fils, l'ohmmètre aurait lu 0,4 Ω.",
        )
    ):
        b += text(480, 306 + 17 * i, line, "mut", 12)
    b += text(466, 420, "Puissance dissipée : P = R × I² = 0,1 W.", "fg", 12)
    b += text(466, 438, "Rester sous la puissance de la pièce,", "mut", 12)
    b += text(466, 454, "couper la sortie avant de déplacer une pince.", "mut", 12)
    return svg(
        760,
        648,
        "Mesure 4 fils d'une résistance de faible valeur avec une alimentation limitée et un voltmètre",
        "Une alimentation de laboratoire en limitation de courant, voyant CC allumé, affiche 0,35 V et 1,000 A ; ses deux pinces crocodile tiennent les extrémités des pattes d'une résistance de 0,1 Ω, 5 W. "
        "Un multimètre, sélecteur sur volts continus, a ses deux pointes sur les pattes, entre les pinces et au ras du corps, pointe rouge du côté de la pince positive ; il lit 0,100 V. "
        "La résistance vaut la tension divisée par le courant : 0,100 V divisé par 1,000 A, soit 0,100 Ω. "
        "Le courant passe par les pinces, le voltmètre ne prélève presque rien : la résistance des cordons et des contacts ne fausse pas la mesure. "
        "En deux fils, l'ohmmètre aurait lu 0,4 Ω.",
        b,
    )


# ------------------------------------------------- presentation figures (#229)
THIN = 'class="wire" stroke-width="1.5"'


def _sym_h(x1: float, x2: float, y: float) -> str:
    """IEC resistor symbol (a rectangle) on a horizontal wire from x1 to x2."""
    c = (x1 + x2) / 2
    return (
        f'  <path class="wire" d="M{x1} {y} H{c - 30} M{c + 30} {y} H{x2}"/>\n'
        f'  <rect class="wire" x="{c - 30}" y="{y - 11}" width="60" height="22"/>\n'
    )


def _sym_v(x: float, y1: float, y2: float) -> str:
    """IEC resistor symbol on a vertical wire from y1 to y2."""
    c = (y1 + y2) / 2
    return (
        f'  <path class="wire" d="M{x} {y1} V{c - 25} M{x} {c + 25} V{y2}"/>\n'
        f'  <rect class="wire" x="{x - 10}" y="{c - 25}" width="20" height="50"/>\n'
    )


def _zigzag(x1: float, x2: float, y: float) -> str:
    """ANSI resistor symbol (a zigzag) on a horizontal wire from x1 to x2."""
    c = (x1 + x2) / 2
    pts = " ".join(
        f"L{c - 30 + 7.5 * i} {y + (0 if i in (0, 8) else (-10 if i % 2 else 10))}"
        for i in range(9)
    )
    return f'  <path class="wire" d="M{x1} {y} H{c - 30} {pts} H{x2}"/>\n'


def _ground(x: float, y: float) -> str:
    return f'  <path class="wire" d="M{x} {y - 12} V{y} M{x - 16} {y} H{x + 16} M{x - 10} {y + 6} H{x + 10} M{x - 4} {y + 12} H{x + 4}"/>\n'


def _led_v(x: float, y1: float, y2: float) -> str:
    """LED symbol on a vertical wire, anode at the top, light arrows to the right."""
    c = (y1 + y2) / 2
    o = f'  <path class="wire" d="M{x} {y1} V{c - 12} M{x} {c + 12} V{y2}"/>\n'
    o += f'  <path class="wire" d="M{x - 14} {c - 12} H{x + 14} L{x} {c + 12} Z M{x - 14} {c + 12} H{x + 14}"/>\n'
    for dy in (-6, 6):
        o += f'  <path {THIN} d="M{x + 18} {c + dy - 4} l12 -10 m-6 0 h6 v6"/>\n'
    return o


def _callout(
    px: float, py: float, tx: float, ty: float, label: str, anchor: str = "start"
) -> str:
    """Thin leader line from the point (px, py) to a label at (tx, ty)."""
    end = ty - 15 if ty > py else ty + 4
    return (
        f'  <path {THIN} d="M{px} {py} L{tx} {end}"/>\n  <circle class="blkf" cx="{px}" cy="{py}" r="3"/>\n'
        + text(tx, ty, label, "fg", 12, anchor, 700)
    )


def _i_arrow(x: float, y: float, label: str) -> str:
    """Current: small blue arrowhead on a vertical wire, pointing down, label on the left (IEC 60375)."""
    return (
        f'  <path class="blue" d="M{x - 6} {y - 6} H{x + 6} L{x} {y + 5} Z"/>\n'
        + text(x - 12, y + 4, label, "blue", 12, "end", 700)
    )


def _u_arrow(x: float, y1: float, y2: float, label: str, anchor: str = "end") -> str:
    """Voltage: amber arrow beside the part, from y1 to its tip at y2 (the + end), label beside it."""
    d = 1 if y2 > y1 else -1
    o = f'  <path class="fa" stroke-width="2" d="M{x} {y1} V{y2 - 7 * d}"/>\n'
    o += f'  <path class="amber" d="M{x - 5} {y2 - 9 * d} H{x + 5} L{x} {y2} Z"/>\n'
    dx = -8 if anchor == "end" else 8
    return o + text(x + dx, (y1 + y2) / 2 + 4, label, "amber", 12, anchor, 700)


def fig_symbol() -> str:
    b = _heading(
        "La résistance : son symbole et ses boîtiers courants",
        "Un seul rôle, s'opposer au passage du courant, mais beaucoup de formes selon la puissance et la précision",
    )
    b += text(24, 100, "Symbole sur un schéma", size=15, weight=700)
    b += _sym_h(40, 260, 150)
    b += text(270, 155, "R1", "fg", 13, weight=700)
    b += text(40, 184, "Norme CEI (internationale) : un rectangle", "mut", 12)
    b += _zigzag(40, 260, 230)
    b += text(270, 235, "R1", "fg", 13, weight=700)
    b += text(40, 264, "Norme ANSI (Amérique) : un zigzag", "mut", 12)
    b += text(40, 300, "Repère R + numéro, valeur à côté :", "mut", 12)
    b += text(40, 316, "« R1 10k » se lit 10 kΩ.", "mut", 12)
    b += '  <path class="grid" d="M318 84 V320"/>\n'
    b += text(340, 100, "Boîtiers courants", size=15, weight=700)
    y = 150
    b += f'  <path {LEG} d="M350 {y} H470 M480 {y} H600"/>\n'
    b += res_h(370, 450, y, 24)
    b += res_h(500, 580, y, 24, bands("brown", "black", "black", "red", "brown"), BLUE)
    b += f'  <path {LEG} d="M618 {y} H742"/>\n'
    b += power_resistor(632, 728, y, "5W 0R47 J", 32)
    for cx, head, sub in (
        (410, "Couche carbone", "1/4 W, ± 5 %"),
        (540, "Couche métallique", "± 1 %"),
        (680, "Puissance (« ciment »)", "5 W et plus"),
    ):
        b += text(cx, y + 36, head, "fg", 12, "middle", 700) + text(
            cx, y + 52, sub, "mut", 12, "middle"
        )
    y = 250
    b += chip(390, y, "103", 64, 32)
    b += chip(500, y, "", 26, 14)
    b += (
        f'  <path {LEG} d="'
        + "".join(f"M{579 + 16 * i} {y + 12} V{y + 34} " for i in range(9))
        + '"/>\n'
    )
    b += f'  <rect x="566" y="{y - 18}" width="154" height="32" rx="4" fill="#20242b"/>\n'
    b += f'  <circle cx="579" cy="{y - 8}" r="3" fill="#ffffff"/>\n'
    b += f'  <text x="650" y="{y + 3}" font-size="12" font-weight="700" text-anchor="middle" fill="#ffffff">4609X-101-103</text>\n'
    for cx, head, sub in (
        (390, "CMS 0805", "2 × 1,25 mm"),
        (500, "CMS 0402", "sans marquage"),
        (643, "Réseau SIP", "8 résistances, point commun"),
    ):
        b += text(cx, y + 56, head, "fg", 12, "middle", 700) + text(
            cx, y + 72, sub, "mut", 12, "middle"
        )
    return svg(
        760,
        340,
        "Symbole de la résistance et boîtiers courants",
        "À gauche, les deux symboles d'une résistance sur un schéma : un rectangle selon la norme CEI internationale, un zigzag selon la norme ANSI utilisée en Amérique, "
        "avec le repère R1 ; « R1 10k » se lit 10 kΩ. "
        "À droite, six boîtiers courants : résistance à couche de carbone à corps beige et 4 anneaux, 1/4 W et 5 % ; résistance à couche métallique à corps bleu et 5 anneaux, 1 % ; "
        "résistance de puissance en boîtier céramique blanc marquée 5W 0R47 J ; résistance CMS 0805 de 2 mm sur 1,25 mm marquée 103 ; minuscule CMS 0402 sans marquage ; "
        "réseau SIP noir à 9 broches, point repérant la broche 1, regroupant 8 résistances reliées à un point commun.",
        b,
    )


def fig_timeline() -> str:
    b = _heading(
        "Deux siècles de résistances",
        "De la loi d'Ohm aux CMS : chaque génération est plus petite et moins chère",
    )
    y = 180
    b += f'  <path class="wire" d="M36 {y} H724 m-10 -7 l10 7 l-10 7"/>\n'
    events = (
        (80, "1827", "Loi d'Ohm", "Georg Ohm"),
        (195, "1881", "L'ohm devient", "unité internationale"),
        (310, "années 1920", "Carbone aggloméré", "et code couleur"),
        (425, "années 1950", "Couche", "de carbone"),
        (540, "années 1960", "Couche métallique", "précision ± 1 %"),
        (655, "années 1980", "CMS à", "couche épaisse"),
    )
    for x, year, head, sub in events:
        b += f'  <circle class="blkf" cx="{x}" cy="{y}" r="6"/>\n'
        b += text(x, y + 28, year, "blue", 13, "middle", 700)
        b += text(x, y + 47, head, "fg", 12, "middle", 700)
        b += text(x, y + 63, sub, "mut", 12, "middle")
    b += text(80, 134, "U = R × I", "blue", 16, "middle", 700)
    b += text(195, 144, "Ω", "fg", 40, "middle", 700)
    b += res_h(
        270,
        350,
        128,
        26,
        bands("brown", "black", "orange", "silver"),
        ("#7b5a3a", "#4a3422"),
    )
    b += res_h(385, 465, 128, 26)
    b += res_h(
        500, 580, 128, 26, bands("brown", "black", "black", "red", "brown"), BLUE
    )
    b += chip(655, 128, "103", 60, 30)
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
        "Frise chronologique de la résistance, de 1827 aux CMS",
        "Une flèche du temps porte six étapes. 1827 : Georg Ohm publie la loi qui porte son nom, notée aujourd'hui U = R × I. "
        "1881 : l'ohm devient une unité internationale. Années 1920 : résistances au carbone aggloméré, à corps brun, et code couleur. "
        "Années 1950 : résistances à couche de carbone. Années 1960 : résistances à couche métallique, précises à 1 %. "
        "Années 1980 : résistances CMS à couche épaisse. Les dates des technologies sont des ordres de grandeur.",
        b,
    )


def fig_cut() -> str:
    b = _heading(
        "Comment on la fabrique : vue en coupe",
        "Une couche résistive sur de la céramique, ajustée à la valeur voulue, puis protégée",
    )
    b += text(24, 100, "Résistance à couche (traversante)", size=15, weight=700)
    y = 205
    b += f'  <path {LEG} d="M40 {y} H104 M336 {y} H410"/>\n'
    b += f'  <rect x="96" y="{y - 46}" width="248" height="92" rx="34" fill="none" stroke="{TAN[1]}" stroke-width="2" stroke-dasharray="6 5"/>\n'
    b += f'  <rect x="120" y="{y - 25}" width="200" height="50" fill="#f5f5f4" stroke="#a8a29e" stroke-width="1.5"/>\n'
    b += f'  <rect x="147" y="{y - 23}" width="146" height="46" fill="#334155"/>\n'
    for i in range(8):
        x = 148 + 19 * i
        b += f'  <path d="M{x} {y + 23} L{x + 12} {y - 23}" stroke="#f5f5f4" stroke-width="4"/>\n'
    for x in (100, 305):
        b += f'  <rect x="{x}" y="{y - 34}" width="35" height="68" rx="4" fill="#9ca3af" stroke="#6b7280" stroke-width="1.5"/>\n'
    b += _callout(112, y - 34, 60, 136, "Calotte métallique")
    b += _callout(141, y + 12, 235, 120, "Bâtonnet de céramique", "middle")
    b += _callout(330, y - 44, 345, 136, "Vernis (coupé ici)")
    b += _callout(165, y + 10, 140, 290, "Couche résistive", "middle")
    b += _callout(264, y + 20, 290, 290, "Rainure en spirale", "middle")
    b += text(290, 306, "allonge le trajet, ajuste la valeur", "mut", 12, "middle")
    b += _callout(395, y, 405, 262, "Patte", "middle")
    b += '  <path class="grid" d="M440 84 V360"/>\n'
    b += text(460, 100, "Résistance CMS (coupe)", size=15, weight=700)
    y = 230
    for x0, sign in ((486, 1), (714, -1)):
        for k, col in enumerate(("#cbd5e1", "#94a3b8", "#e5e7eb")):
            w = 54 - 8 * k
            x = x0 + 4 * k if sign > 0 else x0 - 4 * k - w
            b += f'  <rect x="{x}" y="{y - 36 + 3 * k}" width="{w}" height="{62 - 6 * k}" fill="{col}" stroke="#6b7280" stroke-width="0.8"/>\n'
    b += f'  <rect x="500" y="{y - 20}" width="200" height="40" fill="#f5f5f4" stroke="#a8a29e" stroke-width="1.5"/>\n'
    b += f'  <rect x="530" y="{y - 30}" width="140" height="10" fill="#7c2d12"/>\n'
    b += f'  <rect x="542" y="{y - 40}" width="116" height="10" rx="3" fill="#20242b"/>\n'
    b += _callout(600, y - 40, 600, 125, "Vernis : verre ou époxy", "middle")
    b += _callout(545, y - 25, 470, 160, "Couche résistive")
    b += _callout(590, y + 8, 600, 300, "Substrat en alumine (céramique)", "middle")
    b += _callout(488, y + 22, 470, 330, "Terminaisons : argent, nickel, étain")
    b += text(24, 382, "Pas à l'échelle : une CMS 0603 mesure 1,6 × 0,8 mm.", "mut", 12)
    return svg(
        760,
        400,
        "Vue en coupe d'une résistance à couche traversante et d'une résistance CMS",
        "À gauche, une résistance à couche traversante ouverte : un bâtonnet de céramique blanc porte une couche résistive sombre, "
        "creusée d'une rainure en spirale qui allonge le trajet du courant et ajuste la valeur ; deux calottes métalliques serrent les extrémités et portent les pattes ; "
        "un vernis, représenté en pointillés, enveloppe le tout. "
        "À droite, la coupe d'une résistance CMS : un substrat en alumine porte une couche résistive brune, ajustée à la valeur voulue, "
        "recouverte d'un vernis de verre ou d'époxy noir ; à chaque bout, des terminaisons en trois couches, argent, nickel et étain, enveloppent le substrat. "
        "Pas à l'échelle : une CMS 0603 mesure 1,6 mm sur 0,8 mm.",
        b,
    )


def fig_uses() -> str:
    b = _heading(
        "À quoi elle sert : deux montages de base",
        "Limiter un courant, diviser une tension : on retrouve ces deux montages sur presque toutes les cartes",
    )
    b += text(24, 100, "Limiter le courant d'une DEL", size=15, weight=700)
    x = 90
    b += text(x, 120, "+5 V", "fg", 13, "middle", 700)
    b += _sym_v(x, 128, 222)
    b += text(x + 18, 186, "R", "fg", 13, weight=700)
    b += _led_v(x, 222, 290)
    b += text(x + 38, 266, "DEL", "fg", 13, weight=700)
    b += _ground(x, 312)
    b += _i_arrow(x, 139, "I")
    b += _u_arrow(x - 26, 198, 152, "3 V")
    b += _u_arrow(x - 26, 268, 244, "2 V")
    for i, (line, cls, w) in enumerate(
        (
            ("R = (5 V − 2 V) / 10 mA = 300 Ω", "blue", 700),
            ("→ 330 Ω, la valeur normalisée", "mut", None),
            ("au-dessus (série E12)", "mut", None),
            ("DEL rouge : environ 2 V à 10 mA.", "mut", None),
            ("Sans R, rien ne limite le", "no", 700),
            ("courant : la DEL grille.", "no", 700),
        )
    ):
        b += text(
            170,
            160 + 20 * i + (14 if i > 2 else 0),
            line,
            cls,
            13 if i == 0 else 12,
            weight=w,
        )
    b += '  <path class="grid" d="M400 84 V330"/>\n'
    b += text(420, 100, "Diviser une tension", size=15, weight=700)
    x = 470
    b += text(x, 120, "+12 V", "fg", 13, "middle", 700)
    b += _sym_v(x, 128, 215)
    b += text(x - 18, 182, "R1 10 kΩ", "fg", 13, "end", 700)
    b += _sym_v(x, 215, 290)
    b += text(x - 18, 258, "R2 3,3 kΩ", "fg", 13, "end", 700)
    b += _ground(x, 312)
    b += f'  <path class="blue" d="M{x - 6} 133 H{x + 6} L{x} 144 Z"/>\n'
    b += text(x + 12, 143, "I", "blue", 12, weight=700)
    b += _u_arrow(x + 30, 280, 224, "Us", "start")
    for i, (line, cls, w) in enumerate(
        (
            ("Us = 12 V × 3,3 / 13,3", "blue", 700),
            ("≈ 3,0 V", "blue", 700),
            ("Abaisse une tension pour", "mut", None),
            ("l'entrée d'un microcontrôleur,", "mut", None),
            ("qui ne tire presque rien.", "mut", None),
        )
    ):
        b += text(
            560,
            160 + 20 * i + (14 if i > 1 else 0),
            line,
            cls,
            13 if i < 2 else 12,
            weight=w,
        )
    b += text(
        24,
        360,
        "Courant : flèche bleue sur le fil. Tension : flèche orange à côté du composant, pointée vers la borne + (convention française).",
        "mut",
        12,
    )
    return svg(
        760,
        376,
        "Deux montages de base : limiter le courant d'une DEL et diviser une tension",
        "Convention française : le courant est une petite flèche bleue sur le fil, la tension une flèche orange à côté du composant, pointée vers sa borne positive. "
        "À gauche, une résistance R en série avec une DEL rouge entre +5 V et la masse ; le courant I descend à travers elles ; 3 V aux bornes de R, 2 V aux bornes de la DEL. "
        "R vaut (5 V moins 2 V) divisé par 10 mA, soit 300 Ω, arrondi à 330 Ω, la valeur normalisée au-dessus dans la série E12. "
        "Sans R, rien ne limite le courant et la DEL grille. "
        "À droite, un pont diviseur : R1 de 10 kΩ et R2 de 3,3 kΩ en série entre +12 V et la masse ; la tension de sortie Us, aux bornes de R2, "
        "vaut 12 × 3,3 / 13,3, soit environ 3,0 V, tant que l'entrée branchée sur Vs ne tire presque aucun courant.",
        b,
    )


FIGURES = {
    "lire-la-valeur": (fig_read, []),
    "indices-visuels": (fig_clues, []),
    "mesure-hors-circuit": (fig_out, ["200", "2M"]),
    "mesure-en-circuit": (fig_in, ["200k"]),
    "chute-de-tension": (fig_drop, ["VDC"]),
    "kelvin-4-fils": (fig_kelvin, ["VDC"]),
    "symbole-et-boitiers": (fig_symbol, []),
    "frise": (fig_timeline, []),
    "coupe": (fig_cut, []),
    "deux-montages": (fig_uses, []),
}
