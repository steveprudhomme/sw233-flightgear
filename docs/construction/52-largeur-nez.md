# 52 — Affiner le nez et raccorder la verrière

[English](../en/construction/52-largeur-nez.md)

**But :** comparer cinq largeurs du nez, puis vérifier les pièces qui doivent suivre sa forme.
Le lot78 prépare alpha.16. Son plan préalable est le commit `7e8dee2`.

## Comparer le même dessin avant et après

![Avant : le contour rose dépasse le dessin noir près du pare-brise.](../images/lot78/before/nose-fr.png)

![Après : les cinq traits verts montrent les sections comparées ; le contour rose rejoint mieux le dessin noir.](../images/lot78/after/nose-fr.png)

Les deux images utilisent A1, les mêmes repères d’ailes et une échelle uniforme.
La projection du maillage permet une mesure sans perspective.
Les captures FlightGear servent ensuite à contrôler l’aspect et le mouvement.

| Distance x du repère du modèle | Largeur lue sur A1 | Avant | Après |
|---|---:|---:|---:|
| 0,94 m | 0,72 m | 0,86 m | 0,72 m |
| 0,79 m | 0,70 m | 0,80 m | 0,69 m |
| 0,64 m | 0,68 m | 0,73 m | 0,67 m |
| 0,50 m | 0,60 m | 0,63 m | 0,61 m |
| 0,35 m | 0,48 m | 0,47 m | 0,47 m |

Ces largeurs sont des estimations graphiques. La marge de lecture retenue vaut environ 0,08 m.
Une petite différence ne prouve donc pas une précision au centimètre.
La déformation éventuelle du scan n’est pas mesurée.

C1, C2 et C7 décrivent la structure et l’assemblage du nez.
Ils ne fournissent pas ici les cinq largeurs extérieures recherchées.
Nous conservons cette distinction entre cotes écrites et lectures graphiques.
La pointe, les roues et les hauteurs du profil restent en place.

![Profil A12 après correction de largeur : dessin, projection et superposition.](../images/lot78/after-a12/a12-profile-fr.png)

## Faire suivre les pièces voisines

La réduction est progressive entre la pointe et le pare-brise.
Le verre, les cadres, le joint et les charnières suivent les nouveaux bords.
Le raccord revient à la largeur existante près de l’aile.
La forme arrière de la verrière reste à comparer plus finement.

Le tableau de bord mesure désormais 0,68 m de large.
Le variomètre se déplace de 40 mm vers le centre.
Cet instrument indique la vitesse de montée ou de descente.
Son verre, ses fixations, sa texture et son axe d’aiguille suivent ensemble.
Son diamètre et son étalonnage restent inchangés. Ces positions restent des choix de maquette.

## Vérifier l’ouverture dans FlightGear

1. Charger le paquet alpha.16.
2. Immobiliser le planeur au sol.
3. Ouvrir la verrière avec sa commande habituelle.
4. Observer le raccord près de l’aile pendant le mouvement.
5. Fermer la verrière.
6. Vérifier le retour du cadre sur le bord de la coque.
7. Fermer FlightGear après le contrôle.

![Verrière fermée dans FlightGear après réduction de largeur du nez.](../images/lot78/native/closed.jpg)

![Verrière à mi-ouverture ; le cadre accompagne le verre.](../images/lot78/native/intermediate.jpg)

![Verrière ouverte ; le vitrage arrière demeure en place.](../images/lot78/native/open.jpg)

![Vue du pilote : les trois instruments restent contenus dans le tableau de bord aminci.](../images/lot78/native/cockpit.jpg)

L’essai automatisé utilise FlightGear 2024.1.7 et un modèle de vol nul.
Il impose un contact au sol et une vitesse nulle pour solliciter la commande réelle d’ouverture.
Ce sont des conditions de test : les captures montrent une scène en altitude.
Les positions relevées sont 0, 0,5, 1, puis 0. Le processus de test est fermé.
Cela vérifie l’animation, sans valider le comportement en vol.

## Reproduire les comparaisons

```powershell
python -m tools.nose_audit --output docs/images/lot78/after
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --mesh src/SW233/Models/sw233.ac --output docs/images/lot78/after-a12
```

Les fichiers JSON conservent les mesures et les empreintes des sources.
Les tests vérifient les cinq largeurs, les bordures des instruments et le centre de rotation du variomètre.
Le manuel PDF DITA reste limité à ses rubriques publiées ; cet atelier reste disponible en Markdown.
