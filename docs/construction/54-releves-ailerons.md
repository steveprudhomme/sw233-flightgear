# 54 — Relever les ailerons avant leur découpe

[English](../en/construction/54-releves-ailerons.md)

**But :** retrouver les dimensions des ailerons et conserver une mesure du comportement actuel.
Un aileron est une partie mobile du bord arrière de l’aile. Il aide le planeur à s’incliner.
Cette fiche prépare VIS-78. Le plan préalable est le commit `40a675e`.
Le modèle reste en alpha.17 pendant ce relevé. Aucune pièce ni commande de vol n’est encore modifiée.

## Lire les dimensions écrites

![Plan J1 : stations des ailerons, largeurs, ligne de charnière et surface totale.](../images/lot71/manual-j1.png)

Une station donne une distance depuis le centre de l’appareil, le long de l’aile.
La corde est la distance entre le bord avant et le bord arrière d’une section.
Les valeurs suivantes viennent de J1, page 236 du fichier PDF.

| Repère | Pouces | Mètres |
|---|---:|---:|
| Début de l’aileron | 162 | 4,1148 |
| Fin de l’aileron | 296 | 7,5184 |
| Longueur par aile, obtenue par soustraction | 134 | 3,4036 |
| Largeur au début | 12,45 | 0,31623 |
| Largeur à la fin | 7,15 | 0,18161 |

Le contour est un trapèze. Sa surface vaut la longueur multipliée par la moyenne des deux largeurs.
Pour les deux ailes, les largeurs arrondies donnent **18,2389 pieds carrés**.
J1 et A2 donnent **18,24 pieds carrés**. L’écart de 0,0011 pied carré correspond à l’arrondi des cotes.

Les largeurs placent la charnière à environ **77,5 % de la corde**, depuis le bord avant.
Cette lecture est vérifiée par le calcul : les écarts de largeur restent inférieurs à 0,11 mm.
Il ne faut donc pas interpréter « 77,5 » comme un angle de rotation.
Cette concordance arithmétique ne donne pas la tolérance de fabrication.

## Distinguer les éléments assemblés

J48, page 283 du PDF, montre un assemblage intérieur et un assemblage extérieur pour chaque côté.
J50 et J52 décrivent leurs peaux, longerons, charnières et renforts.
J44 montre le levier et la liaison de commande. J2 place les stations de l’aile.

La découpe devra donc tenir compte de cette séparation.
La largeur du joint, les détails des charnières et leur raccord au profil restent à déterminer.
Une seule grande plaque par aile ne représenterait pas tous ces détails.
Les dessins restent la référence ; le plan de découpe doit être corrigé avant sa mise en œuvre.

## Garder la comparaison image sur image

![Superposition alpha.17 et A1 : les aérofreins violets existent, mais les ailerons restent inclus dans la peau brune des ailes.](../images/lot79/overlay/a1-top-overlay.png)

Cette superposition conservée depuis l’atelier 53 représente le maillage actuel.
Le rapport ne trouve **aucun objet d’aileron séparé**.
La comparaison après découpe devra conserver le contour extérieur au neutre.
La vue de face utilise la demi-aile complète du dessin, car l’autre est tronquée.
Une superposition ne remplace pas le contrôle des dimensions écrites ni celui des mouvements.

## Mesurer la réponse actuelle

A2, page 9 du PDF, donne **38° ± 2° vers le haut** et **18° ± 2° vers le bas**.
Le modèle alpha.17 applique **20,05° dans les deux sens** à pleine commande.
Ces angles existent dans la simulation, mais aucune pièce mobile ne les affiche encore.

Le relevé utilise JSBSim 1.2.3, à 50 nœuds, 5 000 pieds et 970 livres.
Chaque essai repart du même vol plané équilibré. La commande reste appliquée pendant deux secondes, sans pilote automatique.
Dans les résultats, un angle d’aileron positif signifie une descente du bord arrière.

| Commande normalisée | Aileron gauche | Aileron droit | Inclinaison après deux secondes |
|---|---:|---:|---:|
| −1 | −20,05° | +20,05° | −17,50° |
| −0,2 | −4,01° | +4,01° | −3,51° |
| 0 | 0° | 0° | 0° |
| +0,2 | +4,01° | −4,01° | +3,51° |
| +1 | +20,05° | −20,05° | +17,50° |

Les demandes −5 et +5 donnent les mêmes limites que −1 et +1.
Tous les états calculés restent finis pendant ces sept essais.
Le [rapport initial](../images/lot80/before.json) conserve les valeurs précises et les empreintes des fichiers contrôlés.
Ces résultats décrivent le simulateur actuel. Ils ne constituent pas des performances constructeur.

## Refaire le relevé

**Prérequis :** Python avec les dépendances de développement du projet, notamment JSBSim, NumPy et Pillow.

1. Ouvrir un terminal dans le dossier du dépôt.
2. Exécuter la commande suivante.

```powershell
python -m tools.aileron_audit --flight --output build/vis78/releve.json
```

3. Ouvrir `build/vis78/releve.json`.
4. Comparer les angles et les empreintes avec le rapport initial.

Sans `--flight`, le relevé conserve seulement les dimensions et l’inventaire du maillage.
Cette étape n’ouvre pas FlightGear. Les essais visuels suivront la création des pièces mobiles.
La prochaine correction devra coordonner la géométrie, les textures, les angles affichés et les efforts simulés.
