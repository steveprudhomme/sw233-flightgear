# 46 — Retrouver le contour d’aile coté

[English](../en/construction/46-contour-ailes.md)

La version 0.1.0-alpha.12 remplace une section extérieure estimée par un segment droit.
Les cotes viennent du plan J1, page PDF 236 du manuel de maintenance.

## Lire les cotes

La corde est la distance entre le bord avant et le bord arrière d’une section d’aile.

| Repère | Pouces | Mètres |
| --- | --- | --- |
| Début du rétrécissement | 135,50 | 3,4417 |
| Bout d’aile | 306 | 7,7724 |
| Corde intérieure | 60 | 1,524 |
| Corde au bout | 30 | 0,762 |
| Recul du bord avant au bout | 9 | 0,2286 |

![Superposition A1 et alpha.12 : contour extérieur droit ; aérofreins visibles en violet.](../images/lot72/a1-top-overlay.png)

Le modèle garde sa position longitudinale de racine à 1,99 m. Cette position reste une estimation du repère de maquette.
La zone centrale masquée par le fuselage est incluse dans le calcul nominal de surface, pas dans les panneaux visibles.
La surface calculée rejoint les 219,48 pieds carrés de J1 à moins de 0,02 pied carré.
Cette tolérance tient compte des arrondis du plan et de l’export du maillage.

## Comparer dans FlightGear

1. Observer le bord arrière sur la vue de dessus.
2. Vérifier les deux bouts d’ailes sur la vue de face.
3. Comparer les attaches de roues avec la peau de l’aile.

![Vue native de dessus : les portions extérieures des ailes suivent des segments droits.](../images/lot72/top.jpg)

![Vue native de face : ailes et roues d’aile présentes des deux côtés.](../images/lot72/front.jpg)

Les trois vues natives couvrent le dessus, le dessous et la face dans FlightGear 2024.1.7.
La séance de test est fermée. Ces vues en perspective servent au contrôle visuel, pas à la mesure des cotes.

## Vérifier les dimensions

```powershell
python -m unittest discover -s tests -p test_wing_planform.py
python -m unittest discover -s tests -p test_wingtips.py
python -m unittest discover -s tests -p test_dive_brakes.py
```

Deux tests contrôlent les stations, les cordes, le recul, la surface et la symétrie.
Les tests existants vérifient que les roues restent raccordées et que les axes d’aérofreins suivent leurs panneaux.

## Limites

Les hauteurs des sections restent estimées. L’inclinaison visuelle précédente est conservée pour isoler le changement de contour.
Les incidences de 4°, 2,315° et 1°, le dièdre et le profil NACA doivent encore être appliqués dans un repère vérifié.
Les ailerons séparés et la correction des raccords et de la verrière restent ouverts.
Les coefficients de vol ne changent pas. Aucun nouvel essai de vol ni audit global d’accessibilité n’est revendiqué.

La suite complète passe : 138 tests, dont la reconstruction du tutoriel.
