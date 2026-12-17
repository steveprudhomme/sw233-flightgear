# 50 — Mesurer avant de déplacer une pièce

[English](../en/construction/50-reperes-contours.md)

**But :** comparer les contours du modèle alpha.14 avec le dessin A1 du manuel.
Un repère est un point choisi sur le dessin et sur le modèle.
La superposition utilise les deux extrémités complètes de l’aile en vue de dessus.
Elle conserve une seule échelle pour les deux axes.

![Superposition A1 : points du modèle rouges, points du manuel verts, empennage décalé vers l’avant.](../images/lot77/audit/audit-fr.png)

Cette image provient du maillage. Ce n’est pas une capture de FlightGear.
Les pièces gardent leurs positions originales pendant la mesure.

## Lire les écarts

Une valeur positive demande un déplacement vers l’arrière dans ce calage.
Les points sont choisis à la main, avec une incertitude estimée de quatre pixels par point.
À cette échelle, quatre pixels représentent environ quatre centimètres.
La différence entre deux relevés conserve une marge prudente de huit centimètres.
Cette marge ne couvre pas une éventuelle déformation du scan.

| Repère | Écart longitudinal estimé |
|---|---:|
| Pointe de la coque | −0,026 m |
| Bord avant de l’empennage | +0,178 m |
| Bord arrière de l’empennage | +0,205 m |
| Cassure de l’aile gauche | +0,072 m |
| Cassure de l’aile droite | +0,074 m |

Le nez est proche du contour de référence. Sa largeur reste à examiner séparément.
Le déplacement commun du fuselage et de la queue ne résout donc pas ces écarts.
L’empennage demande une vérification de sa position longitudinale.
Les écarts des ailes restent comparables à la marge de lecture.
Conserver la station cotée J1 de 135,5 pouces avant toute nouvelle correction du contour.

## Vérifier les références

A2 donne une longueur totale de 25 pieds 9 pouces, soit 7,8486 mètres.
A2 donne aussi 93 pouces pour l’envergure de l’empennage.
La coque exportée commence pourtant à x = 0,174 m.
Le bord arrière de l’empennage reste à x = 7,8486 m.
Leur distance vaut donc 7,6746 m, et non 7,8486 m.
L’origine du modèle et la pointe actuelle de la coque sont deux repères différents.

La correction précédente du nez ajoute un déplacement variable, maximal à la pointe.
Il faut vérifier la référence de longueur et les extrémités concernées avant de déplacer la queue.
A12 situe le bord avant de racine à la station 66,34 pouces.
Ses stations servent au contrôle longitudinal ; ses hauteurs restent des lectures graphiques.

## Reproduire la comparaison

Depuis la racine du dépôt, exécuter :

```powershell
python -m tools.outline_audit --output docs/images/lot77/audit
```

Ouvrir `audit-fr.png` pour voir les points superposés.
Lire `measurements.json` pour retrouver les coordonnées et les empreintes des sources.
Les images complètes du manuel, du maillage et de leur superposition restent disponibles dans ce dossier.

Ce lot est un diagnostic. Il ne modifie pas la géométrie et ne remplace pas les essais dans FlightGear.
La prochaine correction doit contrôler la charnière, la texture et les vues de dessus et de côté.
