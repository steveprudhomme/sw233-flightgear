# 48 — Ajouter le vrillage des ailes

[English](../en/construction/48-vrillage.md)

Alpha.13 ajoute la variation d’angle donnée par J1, page PDF 236.
Le vrillage diminue l’angle de corde quand on se rapproche du bout d’aile.
Le raccord central reste à sa position précédente.

## Comprendre les deux racines

Le tableau J1 commence à 2 pouces de l’axe. Notre panneau visible commence à 0,44 m, soit environ 17,32 pouces.
L’interpolation du tableau donne déjà 0,193° de vrillage à cette racine visible.
La variation à appliquer entre cette racine et le bout vaut donc environ **2,807°**, et non 3°.
Les 3° restent la valeur constructeur entre les stations 2 et 306 pouces.

| Section | Angle mesuré dans le repère du modèle | Variation depuis la racine visible |
| --- | --- | --- |
| Racine visible, 0,44 m | 9,885° | 0° |
| Station 135,5 pouces | 8,394° | 1,492° |
| Station 306 pouces | 7,078° | 2,807° |

Ces angles absolus restent ceux du modèle. Ils ne remplacent pas les incidences constructeur de 4°, 2,315° et 1°.
L’incidence absolue, le dièdre et le profil NACA restent à corriger séparément.

![Comparatif A1 : ailes vrillées et quatre aérofreins représentés en violet.](../images/lot75/a1-top-overlay.png)

## Vérifier les pièces déplacées

1. Observer les deux ailes depuis la vue de face.
2. Vérifier les attaches des roues sous les bouts d’ailes.
3. Ouvrir les aérofreins et observer les panneaux supérieurs et inférieurs.

![Vue native FlightGear : raccord central conservé et roues d’aile symétriques.](../images/lot75/front.jpg)

Les ensembles de roues tournent rigidement, autour du même repère local.
Leurs points de contact au sol suivent les pneus exportés.
Les coefficients aérodynamiques restent inchangés. Les positions des contacts au sol changent.
Les axes des aérofreins suivent leurs charnières recalées.
Leurs panneaux minces restent une approximation : logements, tringleries et découpes ne sont pas encore détaillés.

## Refaire les contrôles

```powershell
python -m tools.wing_angles --output build/angles.json
python -m unittest discover -s tests
```

Le test du vrillage lit les angles du maillage exporté et les compare directement aux valeurs J1 interpolées.
Les tests de roues vérifient leur diamètre, leur symétrie, leurs attaches et leurs contacts au sol.
La reconstruction du tutoriel vérifie que les recettes produisent les mêmes fichiers.

Les captures utilisent FlightGear 2024.1.7 avec positions imposées, sans essai de vol piloté.
Les séances de test sont fermées après les captures.

La suite complète passe : **139 tests**. Les 18 positions d’aérofreins sont contrôlées sur trois rendus.
Quatre captures supplémentaires éclairent le dessous en retournant le modèle. Ce réglage sert uniquement à la visibilité.

![Aérofreins supérieurs ouverts après le vrillage.](../images/lot75/close-original-upper-1.jpg)

![Aérofreins inférieurs ouverts, modèle retourné pour éclairer le dessous.](../images/lot75/lit-original-underside-lit-1.jpg)
