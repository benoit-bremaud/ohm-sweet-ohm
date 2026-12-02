# Suivi des fiches de composant

Une seule liste de toutes les fiches de composant (familles 1 à 8) : rédigées, prévues et mises de côté, avec leur référence typique, leur nombre de figures et leur état.

## Règles

- **Ordre de rédaction** (décision du 2026-11-30, #228) : par nombre de bornes (2 → 3 → 4 → 5 → 8 → 14+), les composants les plus courants d'abord à chaque niveau ; les numéros du menu sont conservés. Pour l'instant, seuls les composants à panne fréquente ou très fréquente.
- **États** : `prévue` (pas de fiche), `rédigée` (fiche écrite, seulement les arbres de décision `arbre-N.svg`), `illustrée` (au moins une figure en plus des arbres), `relue` (revue ciblée faite, posé à la main).
- **Références secteur** : certaines références typiques sont des composants de cartes secteur, repérées « secteur, voir règles ». Les fiches les citent pour les reconnaître : leur présence signale une carte secteur, hors périmètre (fiche [00](00_securite/README.md)). Les mesures des fiches portent sur les montages basse tension du [menu](README.md#comment-lire-ces-fiches).
- **Figures** : nombre de fichiers `*.svg` du dossier de la fiche. À mettre à jour à chaque figure ajoutée ou retirée : `scripts/figures/test_tracker.py` échoue sinon. Le test vérifie aussi l'état, le numéro de chaque ligne, que chaque fiche du menu a sa ligne et que le nombre de bornes ne diminue jamais dans un tableau.

## Fiches rédigées

Du plus simple au plus complexe : par nombre de bornes, puis du plus fréquent au plus rare. Chaque famille a eu sa revue ciblée (`PROJECT_LOG.md`).

| Ordre | Bornes | Famille | Fiche | Référence typique | N° | Figures | État | Issue |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| — | 2 | Condensateurs | [22 Condensateur électrolytique aluminium](22_condensateur_electrolytique/README.md) | 470 µF 25 V | 22 | 6 | relue | #86 |
| — | 2 | Résistifs | [10 Résistance](10_resistance/README.md) | CFR 1/4 W, 0603 | 10 | 11 | relue | #85 |
| — | 2 | Résistifs | [13 Résistance fusible et fusible](13_fusible/README.md) | 5×20 mm, 1206 | 13 | 4 | relue | #85 |
| — | 2 | Condensateurs | [20 Condensateur céramique (MLCC)](20_condensateur_ceramique/README.md) | 100 nF X7R 0603 | 20 | 5 | relue | #86 |
| — | 2 | Condensateurs | [23 Condensateur tantale](23_condensateur_tantale/README.md) | 10 µF boîtier B | 23 | 4 | relue | #86 |
| — | 2 | Diodes | [40 Diode de redressement](40_diode_redressement/README.md) | 1N4007, M7 | 40 | 7 | illustrée | #88 |
| — | 2 | Résistifs | [12 Thermistance CTN/CTP](12_thermistance/README.md) | NTC 10k 3950 | 12 | 4 | relue | #85 |
| — | 2 | Condensateurs | [21 Condensateur film](21_condensateur_film/README.md) | MKT 100 nF ; X2 (secteur, voir règles) | 21 | 4 | relue | #86 |
| — | 2 | Condensateurs | [24 Supercondensateur](24_supercondensateur/README.md) | 1 F 5,5 V | 24 | 4 | relue | #86 |
| — | 2 | Magnétiques | [30 Inductance](30_inductance/README.md) | CD54 10 µH | 30 | 5 | relue | #87 |
| — | 3 | Résistifs | [11 Potentiomètre](11_potentiometre/README.md) | RK09, 3296W | 11 | 4 | relue | #85 |
| — | 4 | Magnétiques | [31 Self de mode commun](31_self_de_mode_commun/README.md) | WE-CNSW 744230900, DLW5BTM | 31 | 3 | relue | #87 |
| — | 4+ | Magnétiques | [32 Transformateur](32_transformateur/README.md) | PT61018L, 1812TRX | 32 | 4 | relue | #87 |
| — | 5 | Magnétiques | [33 Relais](33_relais/README.md) | SRD-05VDC-SL-C | 33 | 4 | relue | #87 |

## Fiches prévues, dans l'ordre de rédaction

| Ordre | Bornes | Famille | Fiche | Référence typique | N° | Figures | État | Issue |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | Diodes | 43 LED | 5 mm, 0805 | 43 | 0 | prévue | #88 |
| 3 | 2 | Diodes | 41 Diode Schottky | 1N5819, SS34 | 41 | 0 | prévue | #88 |
| 4 | 2 | Diodes | 42 Diode Zener | BZX55C5V1 | 42 | 0 | prévue | #88 |
| 5 | 2 | Diodes | 44 Diode TVS | SMBJ5.0A, P6KE | 44 | 0 | prévue | #88 |
| 6 | 2 | Résistifs | 14 Varistance (MOV) | 14D471K (secteur, voir règles) | 14 | 0 | prévue | #79 |
| 7 | 3 | Transistors | 50 Transistor bipolaire NPN/PNP | BC547/BC557, 2N2222 | 50 | 0 | prévue | #89 |
| 8 | 3 | Transistors | 52 MOSFET canal N/P | IRLZ44N, AO3400/AO3401 | 52 | 0 | prévue | #89 |
| 9 | 3 | CI simples | 61 Régulateur linéaire | 7805, AMS1117 | 61 | 0 | prévue | #90 |
| 10 | 3 | CI simples | 62 Référence TL431 | TL431 | 62 | 0 | prévue | #90 |
| 11 | 3 | Transistors | 55 Thyristor et triac | BT136, BT151 (secteur, voir règles) | 55 | 0 | prévue | #89 |
| 12 | 4 | Diodes | 45 Pont redresseur | DB107, GBU406 | 45 | 0 | prévue | #88 |
| 13 | 4 | CI simples | 60 Optocoupleur | PC817 | 60 | 0 | prévue | #90 |
| 14 | 5 | CI analogiques | 72 Régulateur à découpage | LM2596 | 72 | 0 | prévue | #91 |
| 15 | 8 | CI analogiques | 70 Amplificateur opérationnel | LM358 | 70 | 0 | prévue | #91 |
| 16 | 8 | CI analogiques | 71 Comparateur | LM393 | 71 | 0 | prévue | #91 |
| 17 | 8 | CI simples | 64 NE555 | NE555 | 64 | 0 | prévue | #90 |
| 18 | 8 | CI analogiques | 73 Driver de MOSFET | IR2104 | 73 | 0 | prévue | #91 |
| 19 | 14+ | CI numériques | 82 Microcontrôleur | ATmega328P, STM32 | 82 | 0 | prévue | #92 |

## Fiches mises de côté

Composants à panne occasionnelle ou rare, rédigés plus tard ; même tri que les fiches rédigées. Les numéros 34, 35 et 47 ne sont pas encore au menu ; une issue sous l'épique #79 sera ouverte pour chacun au moment de l'écrire. Les interrupteurs et les connecteurs restent dans la fiche [90](90_inspection_visuelle/README.md) ; le fusible réarmable (PTC) reste dans la fiche [12](12_thermistance/README.md).

| Ordre | Bornes | Famille | Fiche | Référence typique | N° | Figures | État | Issue |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| — | 2 | Magnétiques | 34 Buzzer | 12085 | 34 | 0 | prévue (occasionnel) | #79 |
| — | 2 | Diodes | 47 Diac | DB3 | 47 | 0 | prévue (occasionnel) | #79 |
| — | 2, 4 | CI simples | 63 Quartz et oscillateur | HC-49 16 MHz | 63 | 0 | prévue (occasionnel) | #90 |
| — | 2 | Magnétiques | 35 Perle de ferrite | BLM18 | 35 | 0 | prévue (rare) | #79 |
| — | 2 | Diodes | 46 Varicap | BB910 | 46 | 0 | prévue (rare) | #88 |
| — | 3 | Transistors | 51 Darlington | TIP122 | 51 | 0 | prévue (occasionnel) | #89 |
| — | 3 | Transistors | 54 IGBT | IRG4PC50 | 54 | 0 | prévue (occasionnel) | #89 |
| — | 3 | Transistors | 53 JFET | J201 | 53 | 0 | prévue (rare) | #89 |
| — | 8 | CI numériques | 81 EEPROM | 24C02 | 81 | 0 | prévue (occasionnel) | #92 |
| — | 14 | CI numériques | 80 Portes logiques | 74HC00 | 80 | 0 | prévue (occasionnel) | #92 |
| — | 100+ | CI numériques | 83 Boîtier BGA | — | 83 | 0 | prévue (rare) | #92 |
