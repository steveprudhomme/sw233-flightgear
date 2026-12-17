# 55 — Construire les ailerons mobiles

[English](../en/construction/55-ailerons-mobiles.md)

**But :** séparer les ailerons, puis vérifier leurs mouvements et leur peinture dans FlightGear.
Un aileron aide le planeur à s’incliner. Son axe est la ligne autour de laquelle il tourne.
Le plan préalable est le commit `d249a5c`. Cette correction prépare **alpha.18**.
Les [relevés de l’atelier 54](54-releves-ailerons.md) conservent les cotes et la réponse initiale.

## Séparer les quatre éléments

J48 montre deux éléments par aile : un intérieur et un extérieur.
Le modèle les sépare à la station de 224,75 pouces repérée sur J2.
Les limites nominales restent aux stations de 162 et 296 pouces de J1.
Les stations indiquent des distances depuis le centre de l’appareil, le long de l’aile.

Chaque élément forme maintenant un volume fermé, avec une peau supérieure, une peau inférieure et des bouts fermés.
La peau fixe correspondante est retirée. Les bouts suivent des plans perpendiculaires à l’axe.
Cela conserve le jeu aux extrémités pendant la rotation.
Une première découpe dans le sens de l’aile produisait un contact ; elle a été remplacée avant publication.

![Superposition du modèle alpha.18 sur A1 : les quatre ailerons sont visibles en violet au bord arrière des ailes.](../images/lot80/overlay/a1-top-overlay.png)

La superposition conserve les mêmes repères que l’atelier 54.
Le contour général reste celui de l’aile, avec de petits jeux entre les parties fixes et mobiles.
La vue de face conserve la méthode adaptée à l’aile tronquée du dessin A1.

## Distinguer les cotes des choix de maquette

J49 montre la charnière au bord avant inférieur de l’aileron.
Le modèle utilise un axe droit commun aux deux éléments de chaque aile.
Sa position suit les extrémités de ce bord, avec un abaissement choisi de 2 mm.
Cette position détaillée reste une approximation du profil actuel, qui ne reproduit pas encore exactement le NACA 43012A.

| Élément | Valeur et statut |
|---|---|
| Ligne nominale de charnière | Environ 77,5 % de la corde ; vérification par les largeurs J1. |
| Jeu à chaque bout | 3 mm choisis dans la maquette ; aucune cote de jeu relevée dans le manuel. |
| Retrait de la peau fixe | Plan incliné choisi pour laisser passer l’aileron ; coefficient de pente 0,85 et marge de 2 mm. |
| Course nominale | 38° vers le haut, 18° vers le bas ; A2 donne une tolérance de ±2°. |

La **corde** est la distance du bord avant au bord arrière d’une section d’aile.
La pente du retrait est un choix géométrique. Ce n’est pas un angle ou une dimension constructeur.
Le retrait crée une fente visible près de la charnière. Sa forme et sa largeur demandent encore une comparaison photographique détaillée.
Les charnières, rivets et tringles ne sont pas reproduits comme pièces séparées dans ce lot.

L’enveloppe projetée des quatre éléments vaut environ **1,6868 m²**, contre **1,6946 m²** pour les 18,24 pi² du manuel.
L’écart d’environ 0,46 % comprend les jeux et les choix de découpe sur le profil approximatif.
Cette mesure ne doit pas être présentée comme une égalité exacte avec la surface constructeur.

## Vérifier la rotation et les commandes

Le contrôle des sommets exportés couvre 57 positions, de −38° à +18°, par pas de 1°.
Le plus petit dégagement au plan de retrait vaut **1,60 mm**. Celui des plans d’extrémité vaut **3,01 mm**.
Le test vérifie aussi les axes XML et les quatre volumes fermés.
Ce contrôle échantillonné ne constitue pas une preuve de collision continue de tout l’appareil.
Le [rapport géométrique](../images/lot80/geometry.json) conserve les résultats et l’empreinte du maillage.

Dans JSBSim, un angle positif descend le bord arrière.
Une commande positive descend donc l’aileron gauche de 18° et monte celui de droite de 38°.
La commande opposée inverse les rôles. Les demandes hors limites restent plafonnées.
La livrée et la grille de contrôle recopient les mêmes animations que les pièces d’origine.

Les coefficients de roulis et de lacet utilisent maintenant la moitié de la différence entre les deux angles.
Cela garde une réponse symétrique malgré les courses différentes vers le haut et vers le bas.
Les coefficients numériques historiques restent inchangés ; l’angle effectif maximal passe de 20,05° à 28°.

| Essai à 50 nœuds, 970 livres et 5 000 pieds | Alpha.17 | Alpha.18 |
|---|---:|---:|
| Inclinaison après deux secondes à pleine commande positive | 17,50° | 24,43° |
| Vitesse de roulis après ces deux secondes | 9,81°/s | 13,66°/s |

La commande négative donne les valeurs opposées, à l’arrondi près.
Ce changement d’autorité doit encore être confronté à des données de vol fiables.
Les rapports [avant](../images/lot80/before.json) et [après](../images/lot80/after.json) décrivent seulement le comportement simulé.

## Observer dans FlightGear

1. Charger alpha.18.
2. Choisir une vue extérieure montrant les deux ailes entières.
3. Centrer la commande de roulis.
4. Comparer les quatre éléments au neutre.
5. Appliquer une commande à gauche.
6. Appliquer une commande à droite.
7. Comparer le dessus et le dessous.
8. Fermer FlightGear après le contrôle.

![Vue native au neutre : quatre éléments jaunes suivent le bord arrière des ailes.](../images/lot80/native/upper-0.jpg)

![Vue native avec commande positive : un côté monte et l’autre descend.](../images/lot80/native/upper-1.jpg)

![Vue du dessous éclairé avec commande opposée ; les éléments mobiles restent distincts des haubans.](../images/lot80/native/lower-lit--1.jpg)

Les captures utilisent FlightGear 2024.1.7 et des angles imposés avec le modèle de vol nul.
Le dessous est éclairé en retournant le planeur. Cela ne représente pas un essai de vol.
Une séance distincte avec JSBSim vérifie la liaison de `controls/flight/aileron` vers les angles affichés.
Les commandes −1, 0, +1 et le retour à 0 donnent les angles attendus.
Le [rapport de commande native](../images/lot80/native/controls-native.json) conserve ces lectures.
Le clavier et les périphériques physiques ne sont pas vérifiés par cet essai de propriété.
Tous les processus FlightGear créés pour ces contrôles sont fermés.

## Reproduire les contrôles

**Prérequis :** les dépendances de développement du projet, dont NumPy, JSBSim et Pillow.

```powershell
python -m tools.aileron_audit --flight --output build/vis78/reponse.json
python -m tools.aileron_clearance --output build/vis78/jeux.json
python -m unittest discover -s tests -p test_ailerons.py
python -m tools.check_workbook build/atelier-alpha18
```

Choisir un dossier neuf pour la reconstruction du tutoriel.
La recette suivante est ajoutée aux autres fichiers de l’atelier. La fiche 2 appelle `build_wings` pour fabriquer les ailes.

## Recette des volumes

<!-- atelier-fichier: tools/aileron_geometry.py -->
```python
"""FR : Construire les quatre éléments d’aileron d’après J1, J2 et J48.
EN: Build four aileron assemblies using J1, J2 and J48.
"""
from math import ceil

import numpy as np

from tools.airframe_geometry import WING_PROFILE, WING_SECTIONS, wing_mesh_sections, wing_point

INNER, JOINT, OUTER = (value*.0254 for value in (162, 224.75, 296))
# FR : Jeux de maquette, non cotés dans le manuel examiné.
# EN: Model clearances, not dimensioned in the examined manual.
END_GAP = .003
HINGE_DROP = .002
SKIN_GAP = .002
RECESS_SLOPE = .85


def section(y):
    """FR : Interpoler les cotes J1 sans déplacer leurs stations.
    EN: Interpolate J1 dimensions without moving their stations.
    """
    span = abs(y)
    for (a, x, c, z), (b, xx, cc, zz) in zip(WING_SECTIONS, WING_SECTIONS[1:]):
        if a <= span <= b:
            t = (span-a)/(b-a)
            return x+t*(xx-x), c+t*(cc-c), z+t*(zz-z)
    raise ValueError('Station hors aile / Station outside wing')


def basis(side, part):
    """FR : Axe droit sous le bord avant inférieur, comme les détails J49.
    EN: Straight axis below the lower leading edge, as in the J49 details.
    """
    if part not in ('inner', 'outer'):
        raise ValueError('Élément inconnu / Unknown assembly')
    # FR : Les deux éléments partagent un axe droit dans cette approximation.
    # EN: Both assemblies share one straight axis in this approximation.
    a, b = INNER, OUTER
    points = []
    for y in (side*a, side*b):
        x, chord, z = section(y)
        h = -.028+(.002+.028)*(.775-.68)/(1-.68)
        points.append(np.array(wing_point((x+.775*chord, y, z+h*chord))))
    # FR : Orienter les deux axes vers la droite pour conserver le signe des angles.
    # EN: Point both axes to the right to retain the angle convention.
    start, end = sorted(points, key=lambda p: p[1])
    axis = (end-start)/np.linalg.norm(end-start)
    y = side*(a+b)/2
    aft = np.array(wing_point((1, y, 0)))-np.array(wing_point((0, y, 0)))
    aft -= axis*np.dot(aft, axis)
    aft /= np.linalg.norm(aft)
    up = np.cross(aft, axis)
    return start-HINGE_DROP*up, axis, aft, up


def clip(points, distance):
    """FR : Garder le côté négatif d’un plan, avec ses intersections.
    EN: Keep the negative side of a plane, including intersections.
    """
    output = []
    for a, b in zip(points, points[1:]+points[:1]):
        da, db = distance(a), distance(b)
        if da <= 0:
            output.append(a)
        if (da <= 0) != (db <= 0):
            output.append(a+(b-a)*da/(da-db))
    return output


def ring(y, side, frame=None, mobile=False):
    """FR : Couper une section dans le plan du bout et le plan de charnière.
    EN: Cut a section with the end plane and hinge plane.
    """
    points = []
    reference = basis(side, 'inner')
    origin, axis, _, _ = reference
    target = (side*y-origin[1])/axis[1]
    for f, h in WING_PROFILE:
        def point(span):
            x, chord, z = section(span*side)
            return np.array(wing_point((x+chord*f, span*side, z+chord*h)))

        # FR : Bouts perpendiculaires à l’axe : leur jeu ne change pas en rotation.
        # EN: Ends perpendicular to the axis retain their clearance during rotation.
        if INNER-1e-10 <= y <= OUTER+1e-10:
            low, high = y-.12, y+.12
            for _ in range(40):
                middle = (low+high)/2
                if side*(np.dot(point(middle)-origin, axis)-target) < 0:
                    low = middle
                else:
                    high = middle
            points.append(point((low+high)/2))
        else:
            points.append(point(y))
    if frame is None:
        return points
    origin, _, aft, up = frame
    if mobile:
        return clip(points, lambda p: -np.dot(p-origin, aft))
    return clip(points, lambda p: (np.dot(p-origin, aft)
                                  + RECESS_SLOPE*np.dot(p-origin, up)+SKIN_GAP))


def build_wings(poly):
    """FR : Fermer les volumes ; les jeux restent visibles au neutre.
    EN: Close volumes; the clearances remain visible at neutral.
    """
    for side in (-1, 1):
        def emit(name, material, *points):
            poly(name, material, *(reversed(points) if side < 0 else points))

        def connect(name, first, second):
            for i in range(len(first)):
                emit(name, 0, first[i-1], first[i], second[i], second[i-1])

        for a, b, part in ((WING_SECTIONS[0][0], INNER, None),
                           (INNER, JOINT, 'inner'), (JOINT, OUTER, 'outer'),
                           (OUTER, WING_SECTIONS[-1][0], None)):
            frame = basis(side, part) if part else None
            anchors = {a, b} | {row[0] for row in wing_mesh_sections() if a < row[0] < b}
            stations = sorted(anchors)
            rings = [ring(y, side, frame) for y in stations]
            name = f'aile{side}'
            for first, second in zip(rings, rings[1:]):
                connect(name, first, second)
            emit(name, 0, *reversed(rings[0]))
            emit(name, 0, *rings[-1])
            if part:
                count = ceil((b-a)/.2)
                stations = [a+END_GAP+(b-a-2*END_GAP)*i/count for i in range(count+1)]
                rings = [ring(y, side, frame, mobile=True) for y in stations]
                name = f'aileron-{part}{side}'
                for first, second in zip(rings, rings[1:]):
                    connect(name, first, second)
                emit(name, 0, *reversed(rings[0]))
                emit(name, 0, *rings[-1])
```
