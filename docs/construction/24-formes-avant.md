# 24 — Reconstruire le nez, la coque et la verrière

**But :** remplacer les grands morceaux droits de l'avant par des courbes plus fines,
puis vérifier que toutes les pièces se touchent encore. Imagine une coque de bateau :
on dessine plusieurs tranches, puis on tend une peau entre elles.

Ce lot42 est une **interprétation de maquette**. Les photographies montrent des formes,
mais ne donnent pas de nouvelles dimensions constructeur. Nous gardons les repères
et les incertitudes de la [fiche23](23-releves-avant.md). La peinture C-FYLP reste provisoire.
Le mécanisme d'ouverture de la verrière sera construit dans un autre atelier.

> **Lecture historique :** les explications et captures ci-dessous racontent le lot42.
> Le bloc de recette complet est maintenu à jour pour reconstruire la version actuelle.
> Les paramètres modifiés, cadres bleus, joints, fixations et nouveau raccord arrière
> sont expliqués dans la [fiche25](25-finitions-avant.md), à lire avant de lancer la recette.

## 1. Préparer et comprendre les références

Relis EXT-02 (profil oblique), EXT-03 (verrière fermée) et DET-03/05 (verrière ouverte)
dans les analyses [extérieur](../references/analyse-exterieur-lot-01.md) et
[détails](../references/analyse-details-lot-02.md). Les originaux restent dans les
références locales ; leurs droits de publication ne sont pas établis.

Sur une feuille, sépare trois observations :

- le nez est arrondi ; une pointe faite de quelques triangles ne suffit pas ;
- le pare-brise est bombé ; son sommet ne doit pas former une longue pente droite ;
- le bas du fuselage possède aussi de vraies cassures : tout arrondir serait une erreur.

Nous n'avons pas mesuré le nez avec les visages, les mains ou les roues de la photo.
La perspective peut les agrandir. Le rapport photographique de la fiche23 aide à
poser une question ; il ne devient pas automatiquement une dimension en mètres.

Avant les modifications, les sous-étapes ont été enregistrées dans le ROADMAP au
commit `14db098`. Le modèle du lot41 sert de témoin. Voici son profil dans FlightGear :

![Profil avant reconstruction](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/avant-nez-profil.png)

## 2. Lire les tranches de la coque

Les axes de notre cahier sont : **x** du nez vers la queue, **y** vers le côté droit,
**z** vers le haut. L'exporteur change ensuite ces axes pour AC3D ; ne les change pas
deux fois ! Une ligne de `HULL` contient six nombres :

| Colonne | Ce qu'elle décrit | Exemple à x = 0,91 m |
|---|---|---|
| x | position de la tranche | 0,91 |
| r | demi-largeur de la partie basse | 0,425 |
| z | hauteur du centre de cette partie basse | −0,27 |
| h | profondeur sous ce centre | 0,32 |
| rim | demi-largeur au bord du cockpit | 0,397 |
| sill | hauteur de ce bord | 0,07 |

À cet endroit, la largeur au bord vaut `2 × 0,397 = 0,794 m` et le point le plus bas
vaut `−0,27 − 0,32 = −0,59 m`. Ces calculs décrivent **notre fichier**, pas une mesure
prise sur un véritable SGS 2-33.

Les grandes tranches à 0,50 ; 0,91 ; 1,55 ; 2,13 ; 2,78 ; 3,16 ; 3,25 ; 5 et
7,61 m conservent leurs valeurs de coque. Deux petites tranches à 0,04 et 0,10 m
et une extrémité moins pincée remplacent le départ trop anguleux. Les valeurs de ces
nouvelles tranches sont des choix artistiques, révisables avec de vraies cotes.

![Coque seule, trois projections du maillage](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-fuselage.png)

## 3. Relier les tranches sans bosses accidentelles

Une règle relie deux points avec un trait droit. Une courbe d'interpolation les relie
plus doucement. `interpolate` utilise une courbe d'Hermite : elle connaît les deux
extrémités et la direction de la courbe à chacune. Lorsque les valeurs changent de
sens, la pente devient nulle. Cela évite d'inventer une bosse au-delà des valeurs choisies.

`build_enclosure` insère des tranches espacées d'environ 6,5 cm dans la zone avant.
Les repères d'origine restent présents. Une tranche du dessous contient les deux
bords du cockpit et 25 points le long du ventre. Après x = 0,50 m, ces points restent
sur les six pans d'origine : ajouter des points ne transforme pas ces pans en ballon.
Près du nez, une transition les rapproche progressivement d'une ellipse.

**Petit essai :** regarde le nez dans le plan de côté, puis dans le plan de face.
Une belle courbe de côté peut encore être trop étroite de face. Il faut toujours
examiner les deux vues avant de déclarer la forme correcte.

## 4. Construire le bombé du pare-brise

`CANOPY` contient la position, la hauteur au-dessus du bord et un décalage vers
l'arrière. Par exemple, à x = 0,91 m, le sommet monte maintenant de **0,43 m** au-dessus
du bord, contre 0,28 m auparavant. À x = 1,55 m, la hauteur passe de 0,52 à **0,56 m**.
Ce sont des hypothèses de forme issues de la comparaison visuelle, pas des relevés physiques.

Chaque arceau suit une demi-ellipse : 32 intervalles donnent 33 points. Sur les bords,
la hauteur ajoutée vaut zéro ; au milieu, elle atteint la hauteur choisie. Le décalage
vers l'arrière suit la même progression. Le bord de coque et le bord de verre réemploient
**exactement les mêmes points**, comme deux pièces de puzzle dessinées avec le même trait.

![Pare-brise seul](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-pare-brise.png)

![Partie supérieure de verrière](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-verriere.png)

![Vitrage droit](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-vitrage-droit.png)

![Vitrage gauche](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-vitrage-gauche.png)

Les petites surfaces sont triangulées pour ne pas demander à quatre points d'une courbe
de former un seul panneau plat. Le raccord arrière reste opaque sous l'aile.

![Raccord arrière opaque](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-raccord-arriere.png)

## 5. Poser les cadres et fermer les raccords

Les arceaux sont placés à 0,50 ; 1,55 ; 2,13 et 3,16 m. L'ancienne barre intermédiaire
à 0,91 m, qui traversait le pare-brise avant, est retirée. Les longerons latéraux
commencent à 1,55 m. Leur disposition reste à comparer aux pièces exactes de C-FYLP.
Les cadres restent jaunes dans ce lot de forme ; leur bleu et leur quincaillerie
appartiennent à la reprise de livrée et au mécanisme d'ouverture.

![Arceaux](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-arceaux.png)

![Bordures du cockpit](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-bordures-cockpit.png)

![Longerons du vitrage](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-longerons-verriere.png)

Les contours des portes sont conservés comme repères. Ils ne sont pas encore des
portes séparées capables de pivoter. Les deux illustrations permettent de les reconnaître :

![Contour de porte gauche](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-contour-porte-1.png)

![Contour de porte droite](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/piece-contour-porte1.png)

## 6. Lisser la lumière sans effacer les vrais plis

Un contour peut être courbe et pourtant montrer des bandes d'ombre. Lors du premier
essai, chaque face possédait sa propre copie des sommets. Les faces voisines ne
partageaient donc pas leurs points pour calculer une lumière continue.

L'exporteur de la [fiche02](02-maillage.md) partage maintenant les sommets des six
pièces de l'enveloppe. L'exporteur de peinture de la [fiche20](20-livree.md) fait de même.
Le seuil `crease 15` garde une séparation d'éclairage aux angles de plus de 15 degrés.
La position des faces reste la même. Le partage des sommets ne doit pas changer
l'immatriculation, les coordonnées de texture ou le contour d'une aile.

**Trois choses différentes :** davantage de tranches améliore la silhouette ; le
partage des sommets améliore la lumière ; l'anticrénelage adoucit les petits escaliers
des pixels à l'écran. Activer le troisième ne répare pas les deux premiers.

## 7. Écrire la recette complète

Dans ton dossier *Mon-Schweizer*, crée `tools/airframe_geometry.py` avec le Bloc-notes,
en UTF-8, sans ajouter `.txt`. Copie le bloc ci-dessous. Il construit uniquement
l'enveloppe et ses cadres. La fiche02 l'appelle avec `build_enclosure(poly, rod)`.
Il faut donc créer ce fichier **avant** de lancer `fabrique.py`.

<!-- atelier-fichier: tools/airframe_geometry.py -->
```python
"""VIS-05b/c estimated curved enclosure; no changes to aerodynamic geometry."""

from bisect import bisect_right
from math import ceil, cos, exp, pi, sin

# x, lower half-width, lower centre, lower height, rim half-width, sill.
# Model estimates. A smaller sampling interval is not increased measurement accuracy.
# FR : Profil A12 accepté ; cotes longitudinales conservées, hauteurs estimées.
# EN: Accepted A12 profile; longitudinal dimensions retained, heights estimated.
HULL = [
    (0, 0.008, -0.02, 0.008, 0.008, -0.02),
    (0.04, 0.070, -0.04, 0.05, 0.065, 0.02),
    (0.10, 0.130, -0.07, 0.095, 0.12, 0.045),
    (0.22, 0.22, -0.12, 0.15, 0.20, 0.12),
    (0.50, 0.33, -0.18, 0.22, 0.30, 0.22),
    (0.70, 0.38, -0.19, 0.24, 0.36, 0.26),
    (0.95, 0.43, -0.22, 0.25, 0.40, 0.28),
    (1.55, 0.465, -0.27, 0.35, 0.43, 0.245),
    (2.13, 0.47, -0.29, 0.40, 0.44, 0.22),
    (2.78, 0.43, -0.24, 0.37, 0.39, 0.19),
    (3.16, 0.39, -0.21, 0.34, 0.34, 0.15),
    (3.25, 0.38, -0.20, 0.34, 0.33, 0.14),
    (5, 0.21, -0.12, 0.22, 0.18, 0.10),
    (7.61, 0.065, -0.03, 0.105, 0.05, 0.075),
]
# x, height above rim, aft lean of crown. Estimated silhouette, not surveyed dimensions.
NOSE = [
    (0, 0.008, 0),
    (0.04, 0.025, 0),
    (0.10, 0.015, 0),
    (0.22, 0.020, 0),
    (0.50, 0.065, 0),
    (0.70, 0.090, 0),
    (0.95, 0.145, 0),
]
CANOPY = [
    (0.95, 0.145, 0),
    (1.25, 0.52, 0),
    (1.55, 0.56, 0),
    (2.13, 0.58, 0),
    (2.78, 0.57, 0),
    (3.16, 0.54, 0),
]
FAIRING = [(2.49, 0.57, 0), (3.514, 0.50, 0), (4.20, 0.25, 0), (5, 0, 0)]
CABIN_START = 0.95
CABIN_END = 2.49
FRAME_MATERIAL = 14
DIVISIONS = 32
ROOT_Y, ROOT_X, ROOT_CHORD, ROOT_Z = 0.44, 1.99, 1.524, 0.74
WING_PROFILE = ((0, 0), (0.09, 0.054), (0.3, 0.072), (0.72, 0.040),
                (1, 0.002), (0.68, -0.028), (0.19, -0.038))


# FR : J1 fixe les stations, cordes et recul du bord avant ; hauteurs encore estimées.
# EN: J1 defines stations, chords and leading-edge setback; heights remain estimates.
WING_SECTIONS = (
    (ROOT_Y, ROOT_X, ROOT_CHORD, ROOT_Z),
    (135.5*.0254, ROOT_X, 60*.0254, .80),
    (306*.0254, ROOT_X+9*.0254, 30*.0254, .94),
)


# FR : Inclinaison VIS-58 estimée sur A12 dans les axes de maquette.
# EN: VIS-58 inclination estimated from A12 in model axes.
# FR : Ce n'est pas une incidence constructeur ni un paramètre aérodynamique.
# EN: This is not a manufacturer incidence or an aerodynamic parameter.
WING_VISUAL_ANGLE = 10 * pi / 180


def wing_twist(span):
    """FR : Vrillage J1 relatif au raccord visible conservé, en radians.
    EN: J1 twist relative to the retained visible junction, in radians.
    """
    stations = ((2*.0254, 0), (135.5*.0254, 1.685), (306*.0254, 3))

    def angle(y):
        y = max(stations[0][0], min(stations[-1][0], y))
        for (a, u), (b, v) in zip(stations, stations[1:]):
            if y <= b:
                return u+(v-u)*(y-a)/(b-a)
        return stations[-1][1]

    return (angle(max(ROOT_Y, abs(span)))-angle(ROOT_Y))*pi/180


def wing_point(point, rigid_span=None):
    """FR : Ajouter le vrillage relatif autour de la ligne de corde à 30 %.
    EN: Add relative twist around the 30% chord line.

    FR : rigid_span conserve la forme des ensembles de roue.
    EN: rigid_span preserves wheel assembly shape.
    """
    x, y, z = point
    span = max(ROOT_Y, min(WING_SECTIONS[-1][0], abs(y if rigid_span is None else rigid_span)))
    for (a, le, ch, height), (b, le2, ch2, height2) in zip(WING_SECTIONS, WING_SECTIONS[1:]):
        if span <= b:
            t = (span-a)/(b-a)
            px = le+t*(le2-le)+.3*(ch+t*(ch2-ch))
            pz = height+t*(height2-height)
            break
    twist = wing_twist(span)
    ct, st = cos(twist), sin(twist)
    dx, dz = x-px, z-pz
    x, z = px+ct*dx-st*dz, pz+st*dx+ct*dz
    dx, dz = x-ROOT_X, z-ROOT_Z
    c, sn = cos(WING_VISUAL_ANGLE), sin(WING_VISUAL_ANGLE)
    return ROOT_X+c*dx+sn*dz, y, ROOT_Z-sn*dx+c*dz


def wing_local(point):
    """FR : Inverser le repère d’une section pour contrôler ses cotes.
    EN: Invert a section frame to check its dimensions.
    """
    x, y, z = point
    origin = wing_point((0, y, 0))
    along = wing_point((1, y, 0))
    up = wing_point((0, y, 1))
    delta = (x-origin[0], z-origin[2])
    return (sum(delta[k]*(along[j]-origin[j]) for k,j in enumerate((0,2))), y,
            sum(delta[k]*(up[j]-origin[j]) for k,j in enumerate((0,2))))


# FR : J1, stations en pouces ; positions longitudinales depuis le bord avant.
# EN: J1, stations in inches; longitudinal positions from the leading edge.
BRAKE_INNER, BRAKE_OUTER = 75.5 * .0254, 120 * .0254



def wing_mesh_sections():
    """FR : Découper la peau vrillée sans changer les stations cotées J1.
    EN: Subdivide the twisted skin without changing J1 dimensioned stations.

    FR : Le pas de 0,25 m est un choix de maillage, pas une cote constructeur.
    EN: The 0.25 m step is a mesh choice, not a manufacturer dimension.
    """
    anchors = sorted({row[0] for row in WING_SECTIONS} | {BRAKE_INNER, BRAKE_OUTER})
    stations = []
    for a, b in zip(anchors, anchors[1:]):
        count = ceil((b-a)/.25)
        stations.extend(a+(b-a)*i/count for i in range(count))
    stations.append(anchors[-1])
    for y in stations:
        for (a, le, chord, z), (b, le2, chord2, z2) in zip(WING_SECTIONS, WING_SECTIONS[1:]):
            if a <= y <= b:
                t = (y-a)/(b-a)
                yield y, le+t*(le2-le), chord+t*(chord2-chord), z+t*(z2-z)
                break


def brake_panel(side, lower=False):
    """FR : Adapter les rectangles J1 à la peau actuelle, encore approximative.
    EN: Fit J1 rectangles to the current, still approximate wing skin.
    """
    # FR : En dessous, 10,05 pouces aboutissent au bord arrière articulé.
    # EN: Below, the 10.05-inch dimension ends at the hinged aft edge.
    hinge = ROOT_X + (18 + (10.05 if lower else 11)) * .0254
    free = hinge + (-4 if lower else 5.5) * .0254
    profile = sorted(WING_PROFILE[5:]) if lower else WING_PROFILE[:5]

    def point(x, y):
        fraction = (x - ROOT_X) / ROOT_CHORD
        for (a, h), (b, k) in zip(profile, profile[1:]):
            if a <= fraction <= b:
                height = h + (k-h) * (fraction-a)/(b-a)
                break
        else:
            raise ValueError('Brake outside supported wing segment')
        z = ROOT_Z + (y-ROOT_Y) * (.80-.74)/(WING_SECTIONS[1][0]-ROOT_Y)
        # FR : Petit dégagement visuel de 1 mm ; ce n’est pas une cote constructeur.
        # EN: Small 1 mm visual clearance; this is not a manufacturer dimension.
        z += ROOT_CHORD * height + (-.001 if lower else .001)
        return wing_point((x, side*y, z))

    return [point(hinge, BRAKE_INNER), point(hinge, BRAKE_OUTER),
            point(free, BRAKE_OUTER), point(free, BRAKE_INNER)]


def brake_axis(side, lower=False):
    """FR : Placer l’axe sur la charnière réelle du polygone, vers y négatif.
    EN: Place the axis on the polygon hinge, towards negative y.
    """
    a, b, _, _ = brake_panel(side, lower)
    axis = tuple((a[i]-b[i])*side for i in range(3))
    return a, axis


ROOT_TOP = tuple(wing_point((ROOT_X + ROOT_CHORD*f, ROOT_Y, ROOT_Z + ROOT_CHORD*h))
                 for f, h in WING_PROFILE[:5])
ROOT_AFT = ROOT_TOP[-1][0]


def wing_roof(x):
    """FR : Interpoler le toit sur le profil tourné de l'aile.
    EN: Interpolate the roof along the rotated wing profile.
    """
    for a, b in zip(ROOT_TOP, ROOT_TOP[1:]):
        if x <= b[0]:
            t = max(0, min(1, (x-a[0])/(b[0]-a[0])))
            return a[2] + t*(b[2]-a[2])
    return ROOT_TOP[-1][2]


def roof_rise(x):
    """FR : Bomber le vitrage central sans déplacer le bord de l'aile.
    EN: Raise central glazing without moving the wing edge.
    """
    blend = max(0, min(1, (x - ROOT_X) / (ROOT_AFT - ROOT_X)))
    return 0.065 * (1 - blend) + 0.018 * blend


def root_fit(x, ring, rim, sill):
    """Blend the front fixed panes into a roof touching both wing-root upper edges."""
    blend = min(1, max(0, (x - 1.55) / (ROOT_X - 1.55)),
                max(0, (4.20 - x) / (4.20 - ROOT_AFT)))
    blend = blend * blend * (3 - 2 * blend)
    result = []
    for i, (px, y, z) in enumerate(ring):
        if 8 <= i <= 24:
            ny = ROOT_Y * cos(i * pi / DIVISIONS) / cos(pi / 4)
            nz = wing_roof(x) + roof_rise(x) * (1 - (ny / ROOT_Y) ** 2)
        else:
            t = min(i, DIVISIONS - i) / 8
            ny = (rim * (1 - t) + ROOT_Y * t) * (1 if i < 8 else -1)
            nz = sill * (1 - t) + wing_roof(x) * t
        result.append((px * (1 - blend) + x * blend,
                       y * (1 - blend) + ny * blend, z * (1 - blend) + nz * blend))
    return result


def rear_back_x(y, z):
    # FR : DET-06 montre un creux arrondi ; les profondeurs restent estimées.
    # EN: DET-06 shows a rounded recess; depths remain estimates.
    torso = 0.045 * exp(-(y / 0.22) ** 4 - ((z - 0.10) / 0.30) ** 4)
    old_head = 0.065 * exp(-(y / 0.13) ** 4 - ((z - 0.57) / 0.18) ** 4)
    # FR : Raccord fini : un creux elliptique, sans traînée diffuse au-delà du bord.
    # EN: Finite blend: an elliptical recess without a diffuse tail beyond its rim.
    radius = ((y / 0.16) ** 2 + ((z - 0.57) / 0.20) ** 2) ** 0.5
    rounded_head = 0.065 * (1 + cos(pi * radius)) / 2 if radius < 1 else 0.0
    # FR : Raccorder sans déplacer les bords, les vis ni le passage de sangle.
    # EN: Blend without moving edges, screws or the strap passage.
    blend = max(0.0, min(1.0, (0.33-abs(y))/0.06,
                         (z-0.30)/0.06, (0.82-z)/0.03))
    blend = blend * blend * (3-2*blend)
    return 2.42 + torso + old_head + blend * (rounded_head-old_head)


def build_root_details(poly, rod):
    stations = sorted({ROOT_X + (ROOT_AFT-ROOT_X) * i / 48 for i in range(49)}
                      | {p[0] for p in ROOT_TOP})
    for side in (-1, 1):
        # Grey root end cap, visible from inside the cabin, never a yellow open cut.
        ring = [wing_point((ROOT_X + ROOT_CHORD * f, side * ROOT_Y, ROOT_Z + ROOT_CHORD * h))
                for f, h in WING_PROFILE]
        center = wing_point((ROOT_X + ROOT_CHORD * 0.40, side * ROOT_Y, ROOT_Z))
        for a, b in zip(ring, ring[1:] + ring[:1]):
            poly('habillage-racine' + str(side), 15, center,
                 *( (b, a) if side < 0 else (a, b) ))
        # A narrow blue cover follows the exact upper-root contour.
        for a, b in zip(stations, stations[1:]):
            def edge(x, y):
                return (x, side * y, wing_roof(x) + roof_rise(x) * (1 - (y / ROOT_Y) ** 2) + 0.001)
            poly('jonction-bleue' + str(side), FRAME_MATERIAL,
                 edge(a, ROOT_Y), edge(b, ROOT_Y), edge(b, ROOT_Y - 0.026),
                 edge(a, ROOT_Y - 0.026))
    ys = sorted({-0.33 + 0.66 * i / 32 for i in range(33)} | {-0.065, 0.065})
    zs = sorted({-0.19 + 1.01 * i / 48 for i in range(49)} | {0.20, 0.265})
    def point(y, z):
        # FR : B22 et DET-06 : haut resserré. Retrait de 60 mm par côté estimé.
        # EN: B22 and DET-06: narrower top. Estimated 60 mm inset on each side.
        # FR : Conserver le creux central et le passage de sangle sans déformation.
        # EN: Keep the central recess and strap opening without deformation.
        height = max(0.0, min(1.0, (z - 0.265) / (0.82 - 0.265)))
        height = height * height * (3 - 2 * height)
        edge = max(0.0, (abs(y) - 0.16) / (0.33 - 0.16))
        y -= (1 if y >= 0 else -1) * 0.060 * height * edge
        x = rear_back_x(y, z)
        if z > 0.70:
            roof = wing_roof(x) + roof_rise(x) * (1 - (y / ROOT_Y) ** 2) - 0.004
            z += (z - 0.70) / 0.12 * (roof - 0.82)
        return (x, y, z)
    for a, b in zip(ys, ys[1:]):
        for c, d in zip(zs, zs[1:]):
            if a >= -0.065 and b <= 0.065 and c >= 0.20 and d <= 0.265:
                continue  # Actual opening for the belt; no invented grille.
            p, q, r, t = point(a, c), point(b, c), point(b, d), point(a, d)
            poly('dossier-arriere-moule', 15, p, r, q)
            poly('dossier-arriere-moule', 15, p, t, r)
    arc = [(0.065 * cos(i * pi / 32), 0.20 + 0.065 * sin(i * pi / 32))
           for i in range(33)]
    for (a, b), (c, d) in zip(arc, arc[1:]):
        # FR : Triangles vers le pilote ; omettre les sommets confondus au sommet.
        # EN: Triangles face the pilot; omit coincident vertices at the crown.
        corners = [point(a, 0.265), point(a, b), point(c, d), point(c, 0.265)]
        for i in (1, 2):
            tri = (corners[0], corners[i], corners[i + 1])
            area_yz = ((tri[1][1]-tri[0][1])*(tri[2][2]-tri[0][2])
                       - (tri[1][2]-tri[0][2])*(tri[2][1]-tri[0][1]))
            if abs(area_yz) > 1e-12:
                poly('dossier-arriere-moule', 15, *tri)
    # Dark recess, not a claimed reproduction of the hidden belt anchor.
    poly('passage-sangle-demi-lune', 3,
         *[(rear_back_x(y, z) + 0.008, y, z) for y, z in reversed(arc)])
    strap = [(2.46, 0.215), (2.43, 0.16), (2.38, 0.06), (2.33, -0.10)]
    for (x, z), (nx, nz) in zip(strap, strap[1:]):
        poly('sangle-dossier-arriere', 8,
             (x, -0.023, z), (x, 0.023, z), (nx, 0.023, nz), (nx, -0.023, nz))
    # Left root opening described by the maintainer. Function and size unconfirmed.
    cx, cz, radius = 2.23, 0.755, 0.032
    circle = [(cx + radius * cos(i * pi / 20), -ROOT_Y + 0.002,
               cz + radius * sin(i * pi / 20)) for i in range(40)]
    circle = [wing_point(p) for p in circle]
    poly('ouverture-racine-gauche', 3, *circle)
    for a, b in zip(circle, circle[1:] + circle[:1]):
        rod('bord-ouverture-gauche', 15, a, b, 0.003)
    for i in range(-3, 4):
        v = i * 0.007
        reach = (radius * radius - v * v) ** 0.5
        rod('grille-racine-gauche', 2, wing_point((cx - reach, -ROOT_Y + 0.004, cz + v)),
            wing_point((cx + reach, -ROOT_Y + 0.004, cz + v)), 0.001)
        rod('grille-racine-gauche', 2, wing_point((cx + v, -ROOT_Y + 0.004, cz - reach)),
            wing_point((cx + v, -ROOT_Y + 0.004, cz + reach)), 0.001)
    for y in (-0.29, 0.29):
        for z in (-0.14, 0.77):
            x, sy, sz = point(y, z)
            rod('vis-dossier-arriere', 9, (x - 0.006, sy, sz), (x, sy, sz), 0.006)



def interpolate(rows, x, column):
    """Monotone cubic Hermite interpolation, with zero slopes at extrema."""
    xs = [r[0] for r in rows]
    ys = [r[column] for r in rows]
    slopes = [(b - a) / (v - u) for a, b, u, v in zip(ys, ys[1:], xs, xs[1:])]
    tangents = [slopes[0]]
    for a, b in zip(slopes, slopes[1:]):
        tangents.append(0 if a * b <= 0 else 2 * a * b / (a + b))
    tangents.append(slopes[-1])
    i = min(max(bisect_right(xs, x) - 1, 0), len(xs) - 2)
    h = xs[i + 1] - xs[i]
    t = (x - xs[i]) / h
    return (
        (2 * t**3 - 3 * t * t + 1) * ys[i]
        + (t**3 - 2 * t * t + t) * h * tangents[i]
        + (-2 * t**3 + 3 * t * t) * ys[i + 1]
        + (t**3 - t * t) * h * tangents[i + 1]
    )


def right_shell_y(rings, x, z):
    """FR : Projeter un point sur les triangles du flanc droit transformé.
    EN: Project a point onto the transformed right-side triangles.

    FR : Les deux derniers sommets relient le bouchain au seuil.
    EN: The last two vertices connect the chine to the sill.
    """
    for a, b in zip(rings, rings[1:]):
        if not a[0][0] - 1e-8 <= x <= b[0][0] + 1e-8:
            continue
        corners = (a[-2], a[-1], b[-1], b[-2])
        for ids in ((0, 1, 2), (0, 2, 3)):
            p, q, r = [corners[i] for i in ids]
            ux, uz, vx, vz = q[0]-p[0], q[2]-p[2], r[0]-p[0], r[2]-p[2]
            det = ux*vz - uz*vx
            if abs(det) < 1e-12:
                continue
            dx, dz = x-p[0], z-p[2]
            u, v = (dx*vz-dz*vx)/det, (ux*dz-uz*dx)/det
            if u >= -1e-8 and v >= -1e-8 and u+v <= 1+1e-8:
                return p[1]+u*(q[1]-p[1])+v*(r[1]-p[1])
    raise ValueError('Point outside right shell / Point hors du flanc droit')


def clip_profile(face, distance, positive):
    result = []
    for a, b in zip(face, face[1:] + face[:1]):
        da, db = distance(a), distance(b)
        ina, inb = da >= -1e-12, db >= -1e-12
        if not positive:
            ina, inb = da <= 1e-12, db <= 1e-12
        if ina:
            result.append(a)
        if ina != inb:
            t = da / (da-db)
            result.append(tuple(a[i]+t*(b[i]-a[i]) for i in range(3)))
    # FR : Retirer les sommets répétés et les résidus sans surface.
    # EN: Remove repeated vertices and zero-area remnants.
    clean = []
    for p in result:
        if not clean or sum((p[i]-clean[-1][i])**2 for i in range(3)) > 1e-20:
            clean.append(p)
    if len(clean) > 1 and sum((clean[0][i]-clean[-1][i])**2 for i in range(3)) < 1e-20:
        clean.pop()
    area = abs(sum(a[0]*b[2]-b[0]*a[2] for a, b in zip(clean, clean[1:]+clean[:1])))
    return clean if len(clean) >= 3 and area > 1e-12 else []


def split_door_skin(rings, front, rear):
    """FR : Partitionner le flanc sans déplacer sa surface triangulée.
    EN: Partition the side without moving its triangulated surface.
    """
    tip_z = front[2] - 0.430


    planes = (lambda p: p[0]-front[0], lambda p: rear[0]-p[0],
              lambda p: p[2]-tip_z-(rear[2]-tip_z)*(p[0]-front[0])/(rear[0]-front[0]))
    panels = []
    for a, b in zip(rings, rings[1:]):
        face = [a[-2], a[-1], b[-1], b[-2]]
        pieces = []
        if b[-1][0] <= front[0]+1e-10 or a[-1][0] >= rear[0]-1e-10:
            pieces.append(('fuselage', face))
        else:
            for ids in ((0, 1, 2), (0, 2, 3)):
                inside = [face[i] for i in ids]
                for plane in planes:
                    outside = clip_profile(inside, plane, False)
                    if outside:
                        pieces.append(('fuselage', outside))
                    inside = clip_profile(inside, plane, True)
                    if not inside:
                        break
                if inside:
                    pieces.append(('porte-peau', inside))
        panels.append(pieces)
    # FR : Partager chaque nouveau sommet avec la face voisine, sans jonction en T.
    # EN: Share each new vertex with the adjacent face, avoiding T-junctions.
    points = set(p for pieces in panels for _, face in pieces for p in face)
    result = []
    for pieces in panels:
        joined = []
        for name, face in pieces:
            boundary = []
            for a, b in zip(face, face[1:]+face[:1]):
                delta = tuple(b[i]-a[i] for i in range(3))
                length2 = sum(v*v for v in delta)
                edge = [(0, a)]
                for p in points:
                    t = sum((p[i]-a[i])*delta[i] for i in range(3))/length2
                    residual = sum((p[i]-a[i]-t*delta[i])**2 for i in range(3))
                    if 1e-9 < t < 1-1e-9 and residual < 1e-18:
                        edge.append((t, p))
                boundary.extend(p for _, p in sorted(edge))
            joined.append((name, boundary))
        result.append(joined)
    return result


def door_window_top(x):
    """FR : Limite inférieure du raccord fixe, avec jeu estimé de 20 mm.
    EN: Lower limit of the fixed junction, with estimated 20 mm clearance.
    """
    floor = sorted(wing_point((ROOT_X + ROOT_CHORD*f, ROOT_Y, ROOT_Z + ROOT_CHORD*h))
                   for f, h in (WING_PROFILE[i] for i in (0, 6, 5, 4)))
    return max(a[2]+(b[2]-a[2])*(x-a[0])/(b[0]-a[0])
               for a, b in zip(floor[:2], floor[1:3]))-.020


def split_side_window(face):
    """FR : Garder fixe le raccord vitré au-dessus du dessous de l'aile.
    EN: Keep the glazed junction above the wing underside fixed.
    """
    # FR : Profil de l'aile exportée ; jeu de 20 mm estimé, non coté.
    # EN: Exported wing profile; estimated 20 mm clearance, not dimensioned.
    floor = sorted(wing_point((ROOT_X + ROOT_CHORD*f, ROOT_Y, ROOT_Z + ROOT_CHORD*h))
                   for f, h in (WING_PROFILE[i] for i in (0, 6, 5, 4)))
    fixed, result = list(face), []
    # FR : Le vitrage s'arrête avant le troisième segment du dessous d'aile.
    # EN: Glazing ends before the third wing-underside segment.
    for a, b in zip(floor[:2], floor[1:3]):
        def distance(p):
            return p[2]-(a[2]+(b[2]-a[2])*(p[0]-a[0])/(b[0]-a[0])-.020)
        mobile = clip_profile(fixed, distance, False)
        if mobile:
            result.append(('vitrage-droit', 4, mobile))
        fixed = clip_profile(fixed, distance, True)
        if not fixed:
            break
    if fixed:
        result.append(('raccord-vitre-droit', 4, fixed))
    return result


def build_enclosure(poly, rod):
    knots = sorted({r[0] for rows in (HULL, NOSE, CANOPY, FAIRING) for r in rows}
                   | {p[0] for p in ROOT_TOP})
    knots = sorted({round(x, 8) for x in knots})
    xs = []
    for a, b in zip(knots, knots[1:]):
        count = max(1, round((b - a) / 0.065)) if a < 5 else 1
        xs.extend(a + (b - a) * i / count for i in range(count))
    xs.append(knots[-1])
    lower, upper = [], []
    for x in xs:
        r, z, h, rim, sill = [interpolate(HULL, x, j) for j in range(1, 6)]
        ring = [(x, -rim, sill)]
        # Keep the six original belly facets aft of the nose. Subdivision alone
        # must not erase the real lower-shell chines seen in the photographs.
        for i in range(25):
            t = i / 4
            j = min(int(t), 5)
            f = t - j
            a, b = pi + j * pi / 6, pi + (j + 1) * pi / 6
            fac_y = (1 - f) * cos(a) + f * cos(b)
            fac_z = (1 - f) * sin(a) + f * sin(b)
            blend = max(0, 1 - x / 0.5)
            angle = pi + i * pi / 24
            ring.append(
                (
                    x,
                    r * ((1 - blend) * fac_y + blend * cos(angle)),
                    z + h * ((1 - blend) * fac_z + blend * sin(angle)),
                )
            )
        ring.append((x, rim, sill))
        lower.append(ring)
        if x <= CABIN_START:
            height, lean = interpolate(NOSE, x, 1), 0
        elif x <= CABIN_END:
            height, lean = interpolate(CANOPY, x, 1), interpolate(CANOPY, x, 2)
        elif x <= 5:
            height, lean = interpolate(FAIRING, x, 1), 0
        else:
            height, lean = 0, 0
        upper.append(
            [
                (
                    x + lean * sin(i * pi / DIVISIONS),
                    rim * cos(i * pi / DIVISIONS),
                    sill + height * sin(i * pi / DIVISIONS),
                )
                for i in range(DIVISIONS + 1)
            ]
        )
        if x > 1.55:
            upper[-1] = root_fit(x, upper[-1], rim, sill)
        if CABIN_START < x < ROOT_X:
            # FR : Relevé A12 estimé ; la petite bulle se place près de l'aile.
            # EN: Estimated A12 tracing; the small crown bulge sits near the wing.
            # FR : Sans décalage longitudinal caché du sommet de chaque section.
            # EN: No hidden longitudinal shift of each section crown.
            crowns = [(CABIN_START, 0.425), (1.075, 0.562), (1.26, 0.659),
                      (1.51, 0.744), (1.76, 0.800), (1.87, 0.815),
                      (ROOT_X, wing_roof(ROOT_X) + roof_rise(ROOT_X))]
            crown = interpolate(crowns, x, 1)
            delta = crown - upper[-1][DIVISIONS // 2][2]
            upper[-1] = [(px, y, z + delta * sin(i * pi / DIVISIONS))
                         for i, (px, y, z) in enumerate(upper[-1])]
        if x >= ROOT_AFT - 1e-8:
            # Straight aft silhouette; retain the section shape and its sill edges.
            start = ROOT_AFT
            start_z = wing_roof(start) + 0.018
            end_x, end_z = HULL[-1][0], HULL[-1][5]
            crown = start_z + (end_z - start_z) * (x - start) / (end_x - start)
            old_height = upper[-1][DIVISIONS // 2][2] - sill
            upper[-1] = [
                (px, y, sill + (crown - sill) *
                 ((pz - sill) / old_height if old_height > 1e-8
                  else sin(i * pi / DIVISIONS)))
                for i, (px, y, pz) in enumerate(upper[-1])]
        # Inclined rear rim: the sill is forward of the roof junction.
        if CABIN_START < x < CABIN_END:
            span = ROOT_X - CABIN_START if x <= ROOT_X else CABIN_END - ROOT_X
            t = (x - CABIN_START) / span if x <= ROOT_X else (CABIN_END - x) / span
            shift = 0.15 * (t * t * (3 - 2 * t))
            lower[-1] = [(px - shift, y, z) for px, y, z in lower[-1]]
            upper[-1] = [(px - shift * max(0, 1 - min(i, DIVISIONS - i) / 8), y, z)
                         for i, (px, y, z) in enumerate(upper[-1])]
    # FR : Fermer la coque avant la poignée distincte, estimée sur A12 et les photos.
    # EN: Close the shell behind the separate handle, estimated from A12 and photos.
    # FR : Atténuer le recul vers le pare-brise ; conserver son raccord et les roues.
    # EN: Fade the setback toward the windscreen; retain its join and wheel positions.
    for k, x in enumerate(xs):
        if x < CABIN_START:
            shift = 0.174 * (1 - x / CABIN_START) ** 2
            lower[k] = [(px + shift, y, z) for px, y, z in lower[k]]
            upper[k] = [(px + shift, y, z) for px, y, z in upper[k]]
    # FR : Largeurs A1 estimées ; conserver x/z et toutes les coutures partagées.
    # EN: Estimated A1 widths; retain x/z and all shared seams.
    for k, station in enumerate(xs):
        if station <= CABIN_START:
            x = lower[k][0][0]
            t = max(0, min(1, (x - 0.35) / 0.60))
            scale = 1 - 0.1625 * t * t * (3 - 2 * t)
        elif station <= ROOT_X:
            x, old_y, _ = upper[k][0]
            target_rim = 0.335 + 0.105 * (x - 0.95) / 0.89
            scale = target_rim / abs(old_y)
        else:
            continue
        lower[k] = [(x, y * scale, z) for x, y, z in lower[k]]
        upper[k] = [(x, y * scale, z) for x, y, z in upper[k]]
    # FR : Incliner le bord avant selon E15 et la photo de profil ; 25 mm estimés.
    # EN: Slope the front rim from E15 and the side photo; estimated 25 mm.
    # FR : Déplacer les sections partagées du nez et du verre, sans changer le seuil.
    # EN: Move shared nose and glass sections without changing the sill.
    for k, station in enumerate(xs):
        if 0.50 < station < 1.075:
            t = ((station - 0.50) / (CABIN_START - 0.50) if station <= CABIN_START
                 else (1.075 - station) / (1.075 - CABIN_START))
            shift = 0.025 * t * t * (3 - 2 * t)
            upper[k] = [(x - shift * sin(i * pi / DIVISIONS), y, z)
                        for i, (x, y, z) in enumerate(upper[k])]
    front_id = min(range(len(xs)), key=lambda k: abs(xs[k] - ROOT_X))
    rear_id = min(range(len(xs)), key=lambda k: abs(xs[k] - CABIN_END))
    front, rear = lower[front_id][-1], lower[rear_id][-1]
    door_skin = split_door_skin(lower, front, rear)
    rod("poignee-nez", 9, (0, 0, -0.02), (0.20, 0, -0.02), 0.012)
    upper_faces = []
    cut_points = set()
    for k, (a, b) in enumerate(zip(lower, lower[1:])):
        for j in range(len(a) - 1):
            if j == len(a)-2:
                for name, face in door_skin[k]:
                    poly(name, 0, *face)
            else:
                poly("fuselage", 0, a[j], a[j + 1], b[j + 1], b[j])
        front = xs[k + 1] <= CABIN_START
        cabin = xs[k] >= CABIN_START and xs[k + 1] <= CABIN_END
        a, b = upper[k], upper[k + 1]
        for j in range(DIVISIONS):
            fairing = CABIN_END <= xs[k] < 5
            if fairing:
                name = "raccord-arriere"
            elif front or not cabin:
                name = "fuselage"
            elif xs[k] < ROOT_X:
                name = "pare-brise"
            elif j < 8:
                name = "vitrage-droit"
            elif j >= 24:
                name = "vitrage-gauche"
            else:
                name = "verriere"
            m = 0 if name in ("fuselage", "raccord-arriere") else 4
            for face in ([a[j], a[j + 1], b[j + 1]], [a[j], b[j + 1], b[j]]):
                if name == 'vitrage-droit':
                    pieces = split_side_window(face)
                    cut_points.update(p for _, _, part in pieces for p in part if p not in face)
                    upper_faces.extend(pieces)
                else:
                    upper_faces.append((name, m, face))
    # FR : Insérer les points de découpe sur les faces adjacentes aussi.
    # EN: Insert cut points on adjacent faces as well.
    window_edges = {}
    for name, material, face in upper_faces:
        boundary = []
        for a, b in zip(face, face[1:]+face[:1]):
            delta = tuple(b[i]-a[i] for i in range(3))
            length2 = sum(v*v for v in delta)
            edge = [(0, a)]
            for p in cut_points:
                t = sum((p[i]-a[i])*delta[i] for i in range(3))/length2
                residual = sum((p[i]-a[i]-t*delta[i])**2 for i in range(3))
                if 1e-9 < t < 1-1e-9 and residual < 1e-18:
                    edge.append((t, p))
            boundary.extend(p for _, p in sorted(edge))
        poly(name, material, *boundary)
        if name == 'vitrage-droit':
            for a, b in zip(boundary, boundary[1:]+boundary[:1]):
                edge = tuple(sorted(tuple(round(v, 8) for v in p) for p in (a, b)))
                window_edges[edge] = window_edges.get(edge, 0)+1
    # FR : Cadre propre à la porte ; section de 12 mm estimée.
    # EN: Separate door frame; estimated 12 mm section.
    for (a, b), count in window_edges.items():
        if count == 1:
            def inset(p):
                x, y, z = p
                front_ring = upper[front_id][:9]
                front_x = front_ring[-1][0]
                for first, last in zip(front_ring, front_ring[1:]):
                    if first[2]-1e-7 <= z <= last[2]+1e-7:
                        t = (z-first[2])/(last[2]-first[2])
                        front_x = first[0]+t*(last[0]-first[0])
                        break
                if abs(x-front_x) < 1e-6:
                    x += .012
                elif abs(x-CABIN_END) < 1e-6:
                    x -= .012
                if abs(z-door_window_top(p[0])) < 1e-6:
                    z -= .006
                return (x, y+.006, z)
            rod('cadre-porte', FRAME_MATERIAL, inset(a), inset(b), .006)
    # FR : Doublure intérieure grise ; séparation de 4 mm estimée.
    # EN: Grey inner liner; estimated 4 mm separation.
    door_front, door_rear = lower[front_id][-1], lower[rear_id][-1]
    cx = (2*door_front[0]+door_rear[0])/3
    cz = (2*door_front[2]+door_rear[2]-.430)/3
    # FR : Marge estimée : doublure réduite à 94 % autour du centre du triangle.
    # EN: Estimated margin: liner scaled to 94% about the triangle centre.
    def liner_point(p):
        x, z = cx+.94*(p[0]-cx), cz+.94*(p[2]-cz)
        return (x, right_shell_y(lower, x, z)-.004, z)
    for pieces in door_skin:
        for name, face in pieces:
            if name == 'porte-peau':
                poly('doublure-porte', 15, *(liner_point(p) for p in reversed(face)))
    # Upper and lower boundaries share every cap edge, including the flat tail deck.
    poly("fuselage", 0, *reversed(lower[0] + upper[0][1:-1]))
    poly("fuselage", 0, *(lower[-1] + upper[-1][1:-1]))
    cabin_ids = [i for i, x in enumerate(xs) if CABIN_START <= x <= CABIN_END]

    def inset_trim(p):
        # FR : Jeu estimé du cadre arrière ; ce déplacement ne modifie pas l'aile.
        # EN: Estimated rear-frame clearance; this displacement does not change the wing.
        blend = max(0, min(1, (p[0] - 1.60) / 0.24))
        return (p[0] - 0.020 * blend, p[1], p[2])

    def trim(name, a, b, radius, moving=False):
        if moving:
            a, b = inset_trim(a), inset_trim(b)
        # Rubber bead behind the blue metal frame; offsets are model estimates.
        def back(p):
            return (p[0] - 0.016, p[1], p[2])
        rod("joint-mobile" if moving else "joints-verriere",
            3, back(a), back(b), radius + 0.004)
        rod("cadre-mobile" if moving else name, FRAME_MATERIAL, a, b, radius)

    for k in cabin_ids[:-1]:
        for j in (0, DIVISIONS):
            if j == 0 and xs[k] >= ROOT_X:
                continue  # FR : Seuil porté par la porte. EN: Door carries this sill.
            trim("bordures-cockpit", upper[k][j], upper[k + 1][j], 0.014, xs[k] < ROOT_X)
    for x in (CABIN_START, ROOT_X, CABIN_END):
        k = min(range(len(xs)), key=lambda i: abs(xs[i] - x))
        for j, (a, b) in enumerate(zip(upper[k], upper[k][1:])):
            if x == CABIN_END and j < 8:
                limit = door_window_top(x)+.016
                if b[2] <= limit:
                    continue
                if a[2] < limit:
                    t = (limit-a[2])/(b[2]-a[2])
                    a = tuple(a[i]+t*(b[i]-a[i]) for i in range(3))
            trim("arceaux", a, b, 0.014, x <= ROOT_X)
        for p in upper[k][::4]:
            if x == CABIN_END and p[1] > 0 and p[2] < door_window_top(x):
                rod('vis-porte', 9, (p[0]-.019, p[1]+.006, p[2]),
                    (p[0]-.012, p[1]+.006, p[2]), .0035)
                continue
            if x == ROOT_X and p[1] > 0:
                # FR : Vis côté avant du montant, hors du passage de porte.
                # EN: Screws on the forward side of the post, clear of the door.
                p = (p[0]-.022, p[1], p[2])
            if x <= ROOT_X:
                p = inset_trim(p)
            rod(
                "vis-mobiles" if x <= ROOT_X else "fixations-cadres",
                9,
                (p[0] + 0.012, p[1], p[2]),
                (p[0] + 0.019, p[1], p[2]),
                0.0035,
            )
    for k in cabin_ids[:-1]:
        if xs[k] >= ROOT_X:
            for j in (8, 24):
                rod("longerons-verriere", FRAME_MATERIAL, upper[k][j], upper[k + 1][j], 0.010)
    # Right-hand latch; the moving group carries it with the front canopy.
    latch = [
        (1.44, 0.445, 0.270),
        (1.46, 0.472, 0.295),
        (1.54, 0.472, 0.290),
        (1.56, 0.445, 0.265),
    ]
    # FR : La poignée suit le déplacement latéral du seuil avant.
    # EN: The latch follows the lateral movement of the front sill.
    latch = [(x, y - 0.065 * (1 - (x - 0.95) / 0.89), z) for x, y, z in latch]
    for a, b in zip(latch, latch[1:]):
        rod("poignee-verriere", 11, a, b, 0.006)
    # FR : Deux charnières sur le nouvel axe incliné du seuil gauche.
    # EN: Two hinges on the revised sloping left-sill axis.
    for x in (1.02, 1.78):
        def hinge(px):
            t = (px - 0.95) / 0.89
            return (px, -0.335 - 0.105 * t, 0.28 - 0.06 * t)
        rod("charnieres-fixes", 9, hinge(x - 0.025), hinge(x + 0.025), 0.012)
    # FR : E1/E4 et photos : porte droite à panneau inférieur triangulaire.
    # EN: E1/E4 and photographs: right door with a triangular lower panel.
    # FR : La fenêtre gauche n'est pas une deuxième porte de fuselage.
    # EN: The left window is not a second fuselage door.
    front_id = min(range(len(xs)), key=lambda k: abs(xs[k] - ROOT_X))
    rear_id = min(range(len(xs)), key=lambda k: abs(xs[k] - CABIN_END))
    front, rear = lower[front_id][-1], lower[rear_id][-1]
    # FR : Profondeur de 430 mm estimée sur E4, non cotée par le constructeur.
    # EN: A 430 mm depth estimated from E4, not a manufacturer dimension.
    tip = (front[0], front[1], front[2] - 0.430)
    for a, b in ((front, tip), (tip, rear)):
        count = max(1, ceil(((b[0]-a[0])**2 + (b[2]-a[2])**2)**0.5 / 0.020))
        line = []
        for i in range(count + 1):
            t = i/count
            x, z = a[0]+t*(b[0]-a[0]), a[2]+t*(b[2]-a[2])
            # FR : Relief de joint estimé : centre à 3 mm du flanc.
            # EN: Estimated seal relief: centre 3 mm above the side surface.
            line.append((x, right_shell_y(lower, x, z) + 0.003, z))
        for p, q in zip(line, line[1:]):
            rod("contour-porte1", 3, p, q, 0.0025)
    # FR : Charnières extérieures estimées ; E4 confirme deux points d'attache.
    # EN: Estimated external hinges; E4 confirms two attachment points.
    hinge_axis = (0, -.02551, .430)
    length = sum(v*v for v in hinge_axis)**.5
    direction = tuple(v/length for v in hinge_axis)
    for center in ((1.84, .455, .22599), (1.84, .48051, -.20401)):
        def along(t):
            return tuple(center[i]+t*direction[i] for i in range(3))
        rod('charnieres-porte-fixes', 9, along(-.018), along(-.0065), .0055)
        rod('charnieres-porte-mobiles', 9, along(-.006), along(.006), .0055)
        rod('charnieres-porte-fixes', 9, along(.0065), along(.018), .0055)
    # FR : Poignée de simulation ; dimensions estimées, variante de verrou à confirmer.
    # EN: Simulation handle; estimated dimensions, latch variant remains unconfirmed.
    rod('poignee-porte', 9, (2.18, .445, .27), (2.18, .468, .27), .003)
    rod('poignee-porte', 9, (2.18, .468, .27), (2.25, .468, .27), .003)
    build_root_details(poly, rod)
    return HULL


# FR : Dimensions de maquette estimées ; manuel PDF 227–228 / H18–H19 sans cotes.
# EN: Estimated model dimensions; manual PDF 227–228 / H18–H19 has no dimensions.
TIP_SPAN = 7.50
TIP_WHEEL_X, TIP_WHEEL_Z = 2.595, 0.550
TIP_RADIUS, TIP_WIDTH = 0.045, 0.030


def build_tip_wheels(poly, rod):
    """FR : Construire deux ensembles en miroir, axes arrière/droite/haut, mètres.
    EN: Build two mirrored assemblies, axes aft/right/up, metres.

    FR : H18 confirme la boucle de ressort et la jambe, pas ces dimensions.
    EN: H18 confirms the spring loop and leg, not these dimensions.
    """
    for side in (-1, 1):
        suffix = str(side)

        def face(name, material, *points):
            # FR : Inverser les faces réfléchies pour garder les normales extérieures.
            # EN: Reverse reflected faces to retain outward normals.
            vertices = [wing_point((x, side * y, z), TIP_SPAN) for x, y, z in points]
            poly(name + suffix, material, *(vertices if side > 0 else vertices[::-1]))

        def bar(name, material, a, b, radius):
            rod(name + suffix, material, wing_point((a[0], side * a[1], a[2]), TIP_SPAN),
                wing_point((b[0], side * b[1], b[2]), TIP_SPAN), radius)

        def plate(name, material, outline, low, high):
            # FR : Extruder un contour fermé ; sens horaire dans le plan x,z.
            # EN: Extrude a closed outline, clockwise in the x,z plane.
            a = [(x, low, z) for x, z in outline]
            b = [(x, high, z) for x, z in outline]
            face(name, material, *a[::-1])
            face(name, material, *b)
            for i in range(len(a)):
                j = (i + 1) % len(a)
                face(name, material, a[i], a[j], b[j], b[i])

        def disc(name, material, radius, low, high, count=24):
            outline = [(TIP_WHEEL_X + radius*cos(-i*2*pi/count),
                        TIP_WHEEL_Z + radius*sin(-i*2*pi/count)) for i in range(count)]
            plate(name, material, outline, low, high)

        # FR : Fixation sous le maillage actuel, au voisinage du bout d'aile.
        # EN: Attachment below the current mesh, near the wing tip.
        mount_y = TIP_SPAN - 0.007
        bar('fixation-roue-aile', 9, (2.38, mount_y, .89), (2.38, mount_y, .97), .009)
        plate('fixation-roue-aile', 9,
              [(2.35, .897), (2.41, .897), (2.41, .889), (2.35, .889)],
              TIP_SPAN-.027, TIP_SPAN+.027)
        bar('ressort-roue-aile', 0, (2.38, mount_y, .90), (2.38, mount_y, .825), .006)
        # FR : Un tour et un huitième ; petit décalage latéral pour séparer les spires.
        # EN: One and one-eighth turns; a small lateral pitch separates the coil.
        coil = []
        for i in range(73):
            angle = pi + 2.25*pi*i/72
            coil.append((2.435+.055*cos(angle), mount_y+.014*i/72, .825+.055*sin(angle)))
        for a, b in zip(coil, coil[1:]):
            bar('ressort-roue-aile', 0, a, b, .006)
        wheel_y = TIP_SPAN + .007
        bar('ressort-roue-aile', 0, coil[-1], (2.62, wheel_y, .60), .006)
        # FR : Support jaune ; face cachée et épaisseur estimées d'après H18 et les photos.
        # EN: Yellow bracket; hidden side and thickness estimated from H18 and photos.
        bracket = [(2.60, .63), (2.64, .615), (2.63, .55), (2.595, .535), (2.58, .55)]
        for direction in (-1, 1):
            center = wheel_y + direction*.021
            plate('support-roue-aile', 0, bracket, center-.002, center+.002)
        bar('support-roue-aile', 0, (2.62, wheel_y-.023, .60),
            (2.62, wheel_y+.023, .60), .008)
        # FR : Pneu légèrement bombé, fixe dans ce lot ; le contact physique vient ensuite.
        # EN: Slightly crowned tyre, fixed in this lot; physical contact follows later.
        profile = [(-.5, .78), (-.32, .96), (0, 1), (.32, .96), (.5, .78)]
        rings = [[(TIP_WHEEL_X + TIP_RADIUS*radius*cos(-i*pi/12),
                   wheel_y + TIP_WIDTH*width,
                   TIP_WHEEL_Z + TIP_RADIUS*radius*sin(-i*pi/12)) for i in range(24)]
                 for width, radius in profile]
        face('roue-aile', 3, *rings[0][::-1])
        face('roue-aile', 3, *rings[-1])
        for a, b in zip(rings, rings[1:]):
            for i in range(24):
                j = (i+1) % 24
                face('roue-aile', 3, a[i], a[j], b[j], b[i])
        disc('moyeu-roue-aile', 9, .017, wheel_y-.017, wheel_y+.017)
        disc('axe-roue-aile', 9, .006, wheel_y-.028, wheel_y+.028, count=6)


# FR : Semelle estimée sur A12 et photos ; H20–H21 confirment quatre appuis.
# EN: Shoe estimated from A12 and photos; H20–H21 confirm four supports.
SKID_PROFILE = [(0.60, -0.36), (0.85, -0.50), (1.15, -0.61),
                (1.55, -0.69), (1.95, -0.72), (2.25, -0.73)]
SKID_WIDTH, SKID_THICKNESS = 0.10, 0.018


def build_skid(poly):
    """FR : Construire une semelle courbe fermée et quatre blocs d'appui.
    EN: Build a closed curved shoe and four support blocks.
    """
    def prism(name, material, rings):
        for a, b in zip(rings, rings[1:]):
            for i in range(4):
                j = (i + 1) % 4
                poly(name, material, a[i], a[j], b[j], b[i])
        poly(name, material, *rings[0][::-1])
        poly(name, material, *rings[-1])

    def ring(x, width, bottom, top):
        return [(x, -width/2, bottom), (x, width/2, bottom),
                (x, width/2, top), (x, -width/2, top)]

    rings = []
    for i in range(67):
        x = 0.60 + (2.25 - 0.60) * i / 66
        top = interpolate(SKID_PROFILE, x, 1)
        rings.append(ring(x, SKID_WIDTH, top-SKID_THICKNESS, top))
    prism('patin', 2, rings)
    for centre in (0.85, 1.25, 1.70, 2.10):
        rings = []
        for x in (centre-0.035, centre+0.035):
            # FR : Joindre le dessus de la semelle au ventre réel du maillage.
            # EN: Join the shoe top to the actual mesh belly.
            shoe = interpolate(SKID_PROFILE, x, 1)
            belly = interpolate(HULL, x, 2)-interpolate(HULL, x, 3)
            if belly <= shoe:
                raise ValueError('Skid support intersects the shoe')
            rings.append(ring(x, 0.075, shoe, belly))
        prism('patin', 3, rings)
```

## 8. Reconstruire et essayer

Dans *Mon-Schweizer*, avec les autres fiches déjà copiées, lance :

```powershell
.\.venv\Scripts\python.exe fabrique.py
.\.venv\Scripts\python.exe dynamique.py
```

Dans une copie du dépôt complet, la commande suivante reconstruit les fichiers
à partir du livre dans un **nouveau dossier vide**, puis les compare aux sources :

```powershell
python -m tools.check_workbook build/verification-formes-42
```

Si ce dossier existe déjà, choisis un autre nom. Ne supprime pas un dossier contenant
un travail que tu souhaites garder. Pour installer le paquet publié, suis la
[fiche12](12-installation.md), avec l'archive `sw233-formes-42.zip` du
[lot42](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/formes-42).

Dans FlightGear, sélectionne une vue extérieure, observe le profil puis l'avant.
Ouvre **SW233**, active la grille UV et regarde le nez. Remets ensuite la peinture.
Reviens à la vue pilote et vérifie les instruments. Les carreaux sont un papier
quadrillé temporaire : ils aident à repérer un trou, un chevauchement ou un étirement.

![Profil reconstruit dans FlightGear](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/apres-nez-profil.png)

![Avant, vue oblique témoin](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/avant-nez-oblique.png)

![Après, même caméra oblique](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/apres-nez-oblique.png)

![Contrôle de la grille sur le nez](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/grid-close.png)

![Vue depuis le siège avant](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/cockpit.png)

## 9. Ce que les vérifications disent vraiment

Le banc utilise FlightGear 2024.1.7, une position au-dessus de CYJN, un ciel et une
heure fixes, une image de 1280 × 720 pixels et un modèle de vol nul. L'appareil est
immobilisé pour comparer ses formes ; ce n'est pas un essai de pilotage.
`tools.reference_bench` reprend les neuf caméras du lot41 et restaure les vues après
les captures. Les vues de détail ciblent x = 1,50 m, avec une distance de caméra de
25 m et un champ de 14° pour le profil, 17° pour les obliques. Le profil sombre est
conservé pour rester comparable au témoin, pas présenté comme une vue de livrée finale.

Les contrôles automatiques vérifient :

- que chaque bord de l'enveloppe appartient exactement à deux faces ;
- que le verre a une surface réelle, que les points sont finis et symétriques
  à la précision d'écriture de 0,00001 m ;
- que l'interpolation ne dépasse pas les valeurs des tranches aux points testés ;
- que la peinture couvre les faces nouvelles et que les UV restent dans leurs images ;
- que les occupants ne traversent pas le toit ou le dessous aux points échantillonnés ;
- que les recettes du livre reproduisent les sources et les outils.

Les plus petits dégagements verticaux échantillonnés tête/toit valent **9,8 cm à
l'avant et 10,8 cm à l'arrière** ; pieds/coque : **10,3 et 13,6 cm**. Ce sont des
résultats du modèle numérique, pas une certification de sécurité ni un relevé réel.
Les mains restent fixes et ne touchent pas nécessairement les commandes.

La comparaison des polygones avec le commit préalable trouve **neuf objets modifiés** :
coque, cinq parties vitrées/opaque de l'enveloppe, arceaux, bordures et longerons.
Les contours de porte, ailes, gouvernes, train, Pitot et instruments gardent leurs
coordonnées. Le FDM reste inchangé. Le partage des sommets de peinture change le
calcul d'éclairage, pas ces coordonnées.

## 10. Ce qui reste à corriger

Le résultat est une première reconstruction plus fine, pas une ressemblance finale
validée. La terminaison du nez, le raccord sous aile, les cadres exacts et les proportions
devront être revus avec tes retours et des cotes réelles. Les ailes, le patin, les sièges,
les harnais, la livrée éclair bleue et les emblèmes ont leurs propres tâches VIS-05.
La verrière est encore fixe. Ne confonds pas une belle image avec un mécanisme qui fonctionne.

Les [preuves et les 77 planches de pièces](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/formes-42)
permettent de revenir sur chaque comparaison. Les planches de pièces sont des projections
du maillage, sans texture ; seules les images portant la mention FlightGear sont des
captures du simulateur.
