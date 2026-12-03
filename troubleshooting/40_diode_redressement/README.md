# 40 Diode de redressement

Le clapet anti-retour de l'électronique : ce qu'elle est, d'où elle vient, comment elle marche et comment on la fabrique, puis comment savoir si elle est saine, en court-circuit ou coupée, et trouver ce qui l'a tuée avant de la remplacer.

## En bref

Une diode de redressement laisse passer le courant dans un seul sens. Elle transforme une tension alternative en tension continue, protège un montage contre l'inversion de la pile et absorbe la surtension d'une bobine qu'on coupe. Sa panne typique est le **court-circuit**, après une surtension ou une surintensité ; la coupure vient ensuite. Le mode diode du multimètre la juge en dix secondes.

[→ Aller directement au dépannage](#6-dépanner)

> **Sécurité** : mesures hors tension → carte débranchée, piles retirées, condensateurs déchargés et vérifiés au voltmètre ; mesures sous tension → alimentation limitée en courant, 50 V continu (25 V alternatif) au plus partout sur la carte (fiche [00](../00_securite/README.md)). Des diodes 1N4007 ou un pont juste derrière la prise secteur signalent une carte secteur : hors périmètre. Derrière un redresseur, le condensateur de filtrage reste chargé après la coupure : le décharger et le vérifier avant de toucher la diode.

## 1 Présentation

Une diode est un composant à deux pattes **polarisé** : l'**anode** (A) et la **cathode** (K), repérée par une bague. Le courant passe de l'anode vers la cathode dès que la tension dépasse un petit seuil, environ 0,6 V pour une diode au silicium ; dans l'autre sens, il est bloqué. Quatre grandeurs la décrivent : la **tension inverse maximale** qu'elle supporte en bloquant (1000 V pour une 1N4007), le **courant moyen direct** (1 A), la **chute de tension directe** (environ 0,8 à 1 V à 1 A) et le **courant de surcharge**, une pointe non répétitive, pas à chaque alternance, comme la charge du condensateur de filtrage à la mise sous tension (30 A sur une demi-sinusoïde de 8,3 ms, condition de la fiche technique).

![Symbole de la diode, un triangle pointé vers une barre, de l'anode A vers la cathode K, et trois boîtiers : 1N4007 en DO-41, 1N5408 en DO-201AD et M7 en CMS SMA, la bague ou le trait repérant la cathode](symbole-et-boitiers.svg)

La série 1N4001 à 1N4007 ne diffère que par la tension inverse : 50 V pour la 1N4001, 1000 V pour la 1N4007. C'est pourquoi la 1N4007 remplace toutes les autres.

## 2 Un peu d'histoire

En 1874, le physicien allemand Ferdinand Braun remarque qu'une pointe métallique posée sur certains cristaux ne conduit bien que dans un sens. Son effet sera exploité, trente ans plus tard, par le détecteur à cristal des premiers postes de radio. En 1904, le Britannique John Ambrose Fleming brevette la valve à vide : un filament chauffé émet des électrons qu'une plaque recueille, jamais l'inverse. C'est la première diode industrielle.

Les redresseurs au sélénium, des empilements de plaques, apparaissent dans les années 1930 et remplacent peu à peu les valves dans les alimentations. En 1940, Russell Ohl découvre aux Bell Labs la jonction PN, cœur de toutes les diodes au silicium. Les diodes de puissance au silicium se répandent dans les années 1950 ; aujourd'hui, une 1N4007 coûte quelques centimes.

![Frise chronologique : 1874 contact redresseur de Braun, 1904 valve à vide de Fleming, années 1930 redresseurs au sélénium, 1940 jonction PN de Russell Ohl, années 1950 diodes de puissance au silicium, aujourd'hui 1N4007 et CMS](frise.svg)

<aside>

**Le saviez-vous ?** Le 23 février 1940, Russell Ohl éclaire un barreau de silicium fendu avec une lampe : un voltmètre branché dessus affiche environ un demi-volt. La fente séparait deux zones de silicium aux impuretés différentes, une jonction PN. Ohl venait de découvrir à la fois la diode moderne et la cellule solaire.

</aside>

## 3 Comment ça marche

Une diode au silicium réunit deux zones : une zone **P**, où manquent des électrons, et une zone **N**, où il y en a en trop. À leur frontière, la **jonction**, se forme une barrière. Dans le sens direct, une tension d'environ 0,6 V suffit à la franchir et le courant passe ; dans le sens inverse, la barrière s'élargit et presque rien ne passe.

<aside>

**Analogie** : un clapet anti-retour dans un tuyau. L'eau qui pousse dans le bon sens ouvre le clapet, au prix d'une petite pression (le seuil) ; l'eau qui revient le referme. Trop de pression à l'envers, et le clapet casse : c'est le claquage.

</aside>

<details>
<summary>Pour aller plus loin : la physique</summary>

- **Seuil** : le courant direct croît très vite avec la tension (loi exponentielle de Shockley). Vers 0,5 à 0,6 V à 1 mA, 0,8 à 1 V à 1 A. La chute diminue d'environ 2 mV par degré : une diode chaude lit moins.
- **Courant inverse** : quelques µA au plus à 25 °C pour une 1N4007, et il double à peu près tous les dix degrés.
- **Claquage** : au-delà de la tension inverse maximale, la jonction conduit brutalement ; l'énergie détruit la puce, le plus souvent en court-circuit.
- **Lenteur** : une diode de redressement met quelques microsecondes à se bloquer (environ 2 µs pour une 1N4007). Parfait à 50 Hz, trop lent pour une alimentation à découpage, qui emploie des diodes rapides ou Schottky (fiche 41).

</details>

## 4 Comment on la fabrique

Une 1N4007, c'est une petite puce de silicium d'environ 1 mm de côté, serrée entre deux pattes en cuivre et noyée dans de l'époxy.

![Vue en coupe : à gauche, la 1N4007 en boîtier DO-41 avec sa puce de silicium entre deux têtes de clou en cuivre, sa passivation, son corps en époxy et sa bague de cathode ; à droite, la puce en coupe, métal d'anode, silicium P+, silicium N peu dopé, silicium N+, métal de cathode](coupe.svg)

<details>
<summary>Pour aller plus loin : les procédés</summary>

- **La puce** : sur une tranche de silicium N peu dopé, on diffuse du bore d'un côté (zone P+) et du phosphore de l'autre (zone N+). L'épaisseur et le dopage de la zone peu dopée fixent la tension inverse ; souvent, les fabricants trient une même puce selon la tension qu'elle tient : 1N4001 ou 1N4007.
- **La passivation** : sur certaines versions (suffixe GP, mention *glass passivated* ou GPP), les flancs de la puce sont recouverts de verre, qui protège la jonction de l'humidité et limite la fuite ; les autres emploient une passivation organique.
- **Le boîtier** : les pattes se terminent par des têtes de clou soudées sur la puce ; l'ensemble est moulé dans l'époxy, puis la bague de cathode est imprimée. En CMS, la même puce va dans un boîtier SMA marqué M7.

</details>

## 5 À quoi elle sert

Sur une carte, une diode de redressement a presque toujours l'un de ces rôles :

- **Redresser** : transformer l'alternatif d'un transformateur en continu, seule (simple alternance) ou par quatre (pont, fiche 45).
- **Protéger contre l'inversion** : en série avec l'entrée, elle bloque une pile ou une alimentation branchée à l'envers ; ou en parallèle sur l'entrée, cathode au + : à l'inversion, elle conduit et fait fondre le fusible.
- **Roue libre** : en parallèle sur la bobine d'un relais ou d'un moteur, elle évacue le courant de la bobine à la coupure, sans quoi la surtension détruirait le transistor qui la commande.

![Deux montages : un redresseur simple alternance, source de 12 V alternatifs, diode D1, condensateur C et résistance R, Us ≈ 16 V à faible charge ; une diode de roue libre D1 sur la bobine d'un relais commandé par un transistor T, le courant de la bobine remontant par D1 à la coupure. Courant : flèche bleue sur le fil ; tension : flèche orange pointée vers la borne +](deux-montages.svg)

<details>
<summary>Quiz : 3 questions avant de dépanner</summary>

1. Au mode diode, une diode lit 0,55 V dans un sens et OL dans l'autre. Est-elle saine ?
   <details><summary>Réponse</summary>Oui : c'est la signature d'une jonction au silicium saine.</details>
2. Quelle est la panne la plus fréquente d'une diode de redressement ?
   <details><summary>Réponse</summary>Le court-circuit, après une surtension ou une surintensité.</details>
3. La diode de roue libre d'un relais est en court-circuit. Que voit-on ?
   <details><summary>Réponse</summary>Le relais ne colle plus et le transistor ou l'alimentation chauffe : la diode court-circuite la bobine dès qu'on la commande.</details>

</details>

## 6 Dépanner

Une diode de redressement meurt le plus souvent **en court-circuit** : surtension sur le secteur ou sur une bobine, courant d'appel trop fort, surchauffe. Elle s'ouvre plus rarement, en général parce qu'après le court-circuit un courant énorme a fondu sa puce ou ses soudures. La mesure qui tranche est le **mode diode** du multimètre, hors tension, dans les deux sens (fiche [01](../01_multimetre/README.md)). Une diode en court-circuit est rarement seule : elle a souvent fait fondre un fusible, et quelque chose l'a fait claquer.

### Identifier le composant

| Type | Aspect | Où on la trouve |
| --- | --- | --- |
| 1N4001 à 1N4007 | corps noir DO-41, environ 5 mm, bague grise | redressement 50 Hz, inversion de polarité, roue libre |
| 1N5400 à 1N5408 | corps noir DO-201AD, environ 9 mm, bague grise | redressement 3 A, entrée d'alimentation |
| M1 à M7 | CMS SMA, pavé noir marqué M7, trait de cathode | mêmes rôles sur les cartes récentes |
| Diode rapide (UF4007, FR107) | même boîtier DO-41, marquage différent | alimentation à découpage : **pas** une 1N4007 |
| Diode Schottky (1N5819, SS34) | même boîtier, marquage différent | basse tension, découpage : fiche 41 |

Lire le marquage **avant** de remplacer : deux diodes au même corps noir ne sont pas interchangeables. Sur une diode noircie, le schéma ou une diode jumelle de la carte donne la référence.

### Modes de défaillance

Classés du plus fréquent au plus rare (consensus des réparateurs et notes de fabricants, voir Sources).

| Mode de défaillance | Fréquence | Cause typique | Ce que la panne implique ailleurs |
| --- | --- | --- | --- |
| Court-circuit | très fréquent | surtension (secteur, bobine sans roue libre), courant d'appel d'un gros condensateur, surchauffe | fusible fondu, résistance série brûlée ; chercher pourquoi elle a claqué : condensateur de filtrage en court-circuit, roue libre absente |
| Soudure fissurée | fréquent (diodes qui chauffent, 1N5408 d'entrée) | cycles thermiques | panne intermittente à chaud ou aux chocs ; refaire les soudures des composants chauds voisins |
| Ouverte | occasionnel | court-circuit suivi d'un courant qui a fondu la puce ou une patte | plus de tension en aval ; contrôler aussi le condensateur et le fusible |
| Fuite inverse | rare | jonction fatiguée par la chaleur | tension continue trop basse, échauffement anormal ; ne se voit qu'à chaud, sous tension (niveau 4) |

### Niveau 1 — Inspection par les sens

- **Vue**, à la loupe : corps fendu, éclaté ou boursouflé ; époxy bruni autour d'une patte ; carte roussie ; anneau sombre autour d'une soudure.
- **Odeur** de brûlé autour de l'entrée d'alimentation.
- **Une diode d'aspect neuf peut être en court-circuit** : le claquage ne laisse souvent aucune trace. L'aspect oriente, la mesure tranche.
- **Repérer la cathode** avant tout : bague sur le corps, barre du symbole sur la sérigraphie.

### Niveau 2 — Mesure hors circuit

Diode sortie de la carte, ou une patte levée (fiche [02](../02_pieges_en_circuit/README.md), « Quand lever une patte »).

1. Sélecteur sur le **mode diode** (fiche [01](../01_multimetre/README.md)).
2. Pointe rouge sur l'**anode**, noire sur la cathode (bague) : sens direct.
3. Pointes inversées : sens inverse.

![Multimètre au mode diode : pointe rouge sur l'anode d'une 1N4007, 0,562 V, jonction saine ; pointes inversées, OL, la jonction bloque](mode-diode.svg)

| Sens direct | Sens inverse | Verdict |
| --- | --- | --- |
| 0,5 à 0,7 V | OL | saine ; une diode de 3 A (1N5408) peut lire un peu moins, vers 0,45 V : comparer avec une pièce saine |
| Moins de 0,1 V, bip | moins de 0,1 V, bip | court-circuit : à remplacer, chercher la cause |
| OL | OL | ouverte (vérifier d'abord le contact des pointes, vernis ou oxydation, et les cordons) |
| Normale | une valeur, ni OL ni ~0 | fuite franche : à remplacer |

![Même mesure sur une diode claquée : 0,003 V dans un sens comme dans l'autre au lieu de 0,5 à 0,7 V puis OL](diode-en-court-circuit.svg)

- Le mode diode injecte environ 1 mA : la lecture est la chute de la jonction à ce courant, pas celle à 1 A.
- Une lecture de 0,15 à 0,4 V en direct sur une petite diode évoque une diode **Schottky** (fiche 41), pas une diode de redressement fatiguée : relire le marquage.
- L'ohmmètre ne remplace pas le mode diode : selon le calibre, il lit une valeur quelconque dans le sens direct, sans signification.

### Niveau 3 — Mesure en circuit

Carte hors tension et déchargée, même méthode qu'au niveau 2. Les chemins parallèles (résistance, enroulement, autre diode) ne peuvent que **faire baisser** les lectures (fiche [02](../02_pieges_en_circuit/README.md)).

| Lecture en circuit | Verdict |
| --- | --- |
| 0,5 à 0,7 V en direct (0,45 V pour une 3 A), OL ou valeur haute en inverse | probablement saine |
| Proche de 0 dans les deux sens | court-circuit probable ; un enroulement de transformateur (quelques ohms) en parallèle lit aussi presque 0 : lever une patte avant de condamner |
| Même valeur dans les deux sens, ni 0 ni OL | une résistance en parallèle : rien de prouvé, lever une patte |
| OL dans les deux sens | ouverte, aucun chemin parallèle |

Dans un **pont** ou deux diodes en série, comparer avec les diodes voisines : la suspecte est celle qui lit différemment. Une diode de roue libre est en parallèle sur sa bobine : la bobine (quelques dizaines à quelques centaines d'ohms) lit quelques centièmes à quelques dixièmes de volt dans les deux sens au mode diode et masque la diode ; lever une patte.

#### Sous tension : la chute directe

Carte sur alimentation limitée en courant, voltmètre en **V continu** aux bornes de la diode, rouge sur l'anode.

| Lecture | Ce qu'elle dit |
| --- | --- |
| 0,6 à 1 V | la diode conduit normalement |
| Toute la tension, cathode positive | la diode bloque : normal si elle doit bloquer (diode de protection montée en parallèle sur l'entrée, roue libre bobine alimentée) |
| Toute la tension, anode positive, aucun courant en aval | diode ouverte |
| Presque 0 V et voyant CC de l'alimentation allumé | court-circuit, dans la diode ou en aval : couper la sortie, mesurer hors tension |

#### Du symptôme à la diode suspecte

| Symptôme | Diode à contrôler en premier | Pourquoi |
| --- | --- | --- |
| Fusible d'entrée fondu, carte basse tension | diode de protection contre l'inversion, diodes de redressement | court-circuit après une inversion ou une surtension |
| Relais qui ne colle plus, transistor de commande chaud | diode de roue libre | en court-circuit, elle court-circuite la bobine |
| Transistor de commande d'un relais détruit à répétition | diode de roue libre | ouverte ou absente : la surtension de coupure tue le transistor |
| Tension continue plus basse en charge, ondulation et ronflement à 50 Hz au lieu de 100 Hz (redresseur à pont ou double alternance) | une diode du pont ou du double redresseur | ouverte : une alternance sur deux manque |
| Panne qui vient à chaud | soudures des diodes de puissance | fissurées |

#### Avant de remplacer une diode en court-circuit

1. Chercher la cause : condensateur de filtrage en aval (fiche [22](../22_condensateur_electrolytique/README.md)), bobine sans roue libre, inversion de polarité, transformateur qui chauffe.
2. Contrôler le **fusible** et la **résistance série** en amont, souvent ouverts avec elle.
3. Remplacer, puis remettre sous tension sur alimentation limitée et contrôler la chute directe.

### Niveau 4 — Méthodes avancées

#### Mesurer la fuite inverse

Diode hors circuit, ou une patte levée (niveau 2). Le mode diode n'injecte qu'environ 2 à 3 V : une diode qui fuit seulement sous sa tension de travail lit OL. Pour la voir, alimentation de laboratoire à 24 V, limite de courant à 10 mA, une résistance de 100 kΩ en série avec la diode **en sens inverse** (cathode vers le +). Voltmètre en V continu aux bornes de la résistance : *I = U / 100 kΩ*.

- Saine : moins de 0,5 V lus, soit moins de 5 µA (valeur maximale de la fiche technique à 25 °C), souvent moins de 1 mV.
- Chauffer doucement la diode au sèche-cheveux : la fuite augmente, mais une diode saine reste sous quelques dizaines de µA. Une fuite qui s'emballe la condamne.
- Rester sous 50 V : au-delà, hors périmètre (fiche [00](../00_securite/README.md)).

#### Caméra thermique

Elle montre la diode qui chauffe anormalement, en fuite ou en surcharge, et le composant en court-circuit qui la surcharge (page i8 et fiche [92](../92_court_circuit/README.md)).

### Arbre de décision

```mermaid
flowchart TD
  A[Diode suspecte, carte hors tension et déchargée] --> B[Repérer la cathode, lire le marquage]
  B --> C{Mode diode en circuit, dans les deux sens}
  C -- 0,45 à 0,7 V puis OL ou valeur haute --> D{Panne intermittente ou seulement sous tension ?}
  D -- non --> E[Diode probablement saine : chercher ailleurs]
  D -- oui --> F[Soudures, chute directe sous tension, fuite inverse]
  C -- presque 0 dans les deux sens --> G[Lever une patte et remesurer]
  G --> H{Encore presque 0 ?}
  H -- oui --> I[Court-circuit : chercher la cause, fusible et résistance série]
  I --> J[Remplacer, remise sous tension sur alimentation limitée]
  H -- non --> L{Lecture hors circuit, tableau du niveau 2}
  L -- 0,45 à 0,7 V puis OL --> E
  L -- OL dans les deux sens --> K
  L -- valeur ni 0 ni OL en inverse --> M[Fuite franche : remplacer, chercher la cause]
  M --> J
  C -- OL dans les deux sens --> K[Diode ouverte : contrôler aussi le condensateur et le fusible]
  K --> J
  C -- même valeur dans les deux sens --> G
```

### Remplacer le composant

| Critère | Règle |
| --- | --- |
| Tension inverse | identique ou supérieure : une 1N4007 remplace toute la série 1N4001 à 1N4006 |
| Courant | identique ou supérieur ; pour 3 A : 1N5408 ; ses pattes plus grosses ne rentrent pas dans les trous d'une 1N4007 |
| Vitesse | une diode rapide (UF, FR, BYV) se remplace par une diode rapide ; **jamais** par une 1N4007 dans une alimentation à découpage, elle y chaufferait et mourrait |
| Schottky | pas de 1N4007 à la place d'une Schottky (trop lente, chute plus forte) ; une Schottky à la place d'une 1N4007 seulement si sa tension inverse et sa fuite conviennent (fiche 41) |
| Sens | bague du côté de la barre de la sérigraphie |
| Montage | une diode qui chauffe (1N5408, diode d'entrée) est montée à quelques millimètres de la carte |

Avant de remettre sous tension : la cause est trouvée, le fusible et la résistance série sont contrôlés, le sens est vérifié, l'alimentation est limitée en courant.

### Aide-mémoire d'établi

- Repérer la cathode (bague) avant de mesurer.
- Mode diode, deux sens : 0,5 à 0,7 V (0,45 V pour une 3 A) puis OL = saine ; presque 0 dans les deux sens = court-circuit ; OL dans les deux sens = ouverte.
- En circuit : une lecture basse n'accuse rien tant qu'une patte n'est pas levée.
- Panne typique : court-circuit. Chercher pourquoi : surtension, roue libre absente, condensateur en court-circuit.
- Fusible fondu près d'une diode : contrôler la diode, et l'inverse.
- 1N4007 remplace 1N4001 à 1N4006 ; jamais à la place d'une diode rapide ou Schottky.
- Première mise sous tension sur alimentation limitée, chute directe contrôlée.

### Mini-glossaire

- **Anode, cathode** : borne d'entrée et borne de sortie du courant direct ; la cathode porte la bague.
- **Tension directe** (*VF*) : chute aux bornes de la diode quand elle conduit.
- **Tension inverse maximale** (*VRRM*) : tension qu'elle supporte en bloquant, de façon répétée.
- **Courant de surcharge** (*IFSM*) : pointe de courant non répétitive qu'elle encaisse, par exemple à la charge du condensateur de filtrage à chaque mise sous tension.
- **Courant inverse** (*IR*) : faible courant de fuite quand elle bloque.
- **Temps de recouvrement** (*trr*) : temps qu'elle met à se bloquer quand la tension s'inverse.
- **Roue libre** : diode qui offre un chemin au courant d'une bobine qu'on coupe.

## Sources

Les faits ci-dessous sont reformulés ; les fréquences de panne sont un classement qualitatif, pas une statistique.

### Présentation

- Wikipédia, *Diode* : principe, symbole, histoire. <https://fr.wikipedia.org/wiki/Diode>
- Wikipedia, *Diode*, § History : Braun et la conduction dissymétrique (1874), valve de Fleming (1904). <https://en.wikipedia.org/wiki/Diode>
- Wikipedia, *Russell Ohl* : découverte de la jonction PN aux Bell Labs en 1940, effet photovoltaïque du barreau fendu. <https://en.wikipedia.org/wiki/Russell_Ohl>
- Wikipedia, *Selenium rectifier* : redresseurs au sélénium, empilements de plaques, années 1930. <https://en.wikipedia.org/wiki/Selenium_rectifier>
- Wikipedia, *1N400x rectifier diode* : série 1N4001 à 1N4007, tensions inverses, usages. <https://en.wikipedia.org/wiki/1N400x_rectifier_diode>

### Dépannage

- Vishay, *1N4001 thru 1N4007 General Purpose Plastic Rectifier*, document 88503 : 1 A, 50 à 1000 V, IFSM 30 A, VF 1,1 V au plus à 1 A, IR 5 µA au plus à 25 °C, trr typique 2 µs, boîtier DO-41. <https://www.vishay.com/docs/88503/1n4001.pdf>
- onsemi, *1N4001 – 1N4007 Axial Lead Standard Recovery Rectifiers* : mêmes grandeurs, courant inverse en fonction de la température. <https://www.onsemi.com/pdf/datasheet/1n4001-d.pdf>
- Vishay, *1N5400 thru 1N5408 General Purpose Plastic Rectifier*, document 88516 : 3 A, boîtier DO-201AD. <https://www.vishay.com/docs/88516/1n5400.pdf>
- S. Goldwasser, *Sci.Electronics.Repair FAQ*, « Testing of semiconductors » : contrôle au mode diode, panne en court-circuit la plus courante, pièges en circuit. <https://www.repairfaq.org/sam/semitest.htm>
- S. Goldwasser, *Sci.Electronics.Repair FAQ*, soudures froides et fissurées : les cycles thermiques fissurent les soudures des composants chauds. <https://www.repairfaq.org/samnew/tvfaq/tvtmmqcs.htm>
