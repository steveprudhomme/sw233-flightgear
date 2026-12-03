# 42 · Comparer le dessus et la face au manuel

[English](../en/construction/42-vues-a1.md) · Français

**Public :** personne qui compare les formes du planeur.
**But :** repérer les écarts sans déformer le dessin pour les masquer.
**Prérequis :** reconnaître les ailes, le fuselage et les empennages.

## Choisir la référence

La planche A1, page PDF 10 du manuel de maintenance, montre le dessus et la face du planeur.
Elle contient aussi un profil et une vue du cockpit. Elle ne contient pas de vue complète du dessous.
La page porte le titre « General Arrangement ». Les dimensions écrites sur A2 restent prioritaires.

La [planche archivée](../images/lot66/manual-a1.png) mesure 1855 × 2400 pixels.
Le [rapport de calage](../images/lot66/a1-alignment.json) donne ses empreintes, les repères et les transformations.
Une empreinte permet de vérifier que le fichier utilisé reste identique.

## Lire la comparaison du dessus

1. Repérer le contour noir du manuel.
2. Repérer les contours colorés du modèle alpha.9.
3. Comparer le nez, les ailes et la queue.

![Vue de dessus : les ailes suivent largement le dessin, mais la queue colorée est anguleuse et décalée.](../images/lot66/a1-top-overlay.png)

*Figure 1 — Projection sans perspective. Brun : ailes ; rose : coque et queue ; bleu : vitrage ; vert : train et haubans.*

Le calage utilise les bords avant aux extrémités des ailes. Leur écart vaut 15,5448 mètres dans le modèle.
La même échelle s’applique aux deux axes. Aucune déformation séparée en longueur ou en largeur n’est appliquée.
Le rapport vaut environ 100,68 pixels par mètre. Une lecture incertaine de quatre pixels représente environ quatre centimètres.
Cette estimation ne couvre pas les déformations possibles du scan.

Les ailes et le nez suivent globalement le dessin. La coque paraît plus large dans la zone du cockpit.
L’empennage horizontal possède des coins coupés ; le manuel montre des extrémités arrondies.
Son contour est aussi décalé vers l’avant. Sa largeur reste proche de celle du dessin.
Ces observations guident la prochaine correction ; elles ne constituent pas des cotes constructeur.

## Comprendre la limite de la vue de face

![Vue de face : les extrémités des ailes sont alignées, mais le fuselage du dessin se trouve à gauche de celui du modèle.](../images/lot66/a1-front-overlay.png)

*Figure 2 — Calage sur les extrémités des ailes, sans correction artificielle de la position du fuselage.*

Le dessin place le centre du fuselage vers le pixel 574. Le milieu entre ses extrémités d’ailes se situe vers 765.
Cet écart d’environ 191 pixels empêche de traiter cette vue comme un dessin symétrique coté.
L’échelle obtenue vaut environ 76,49 pixels par mètre. Quatre pixels représentent environ cinq centimètres.
Le dessin de face et le dessin de dessus n’ont donc pas la même échelle.

Ne pas déplacer le fuselage du modèle pour rejoindre ce décalage.
Vérifier la forme frontale avec une autre source avant de modifier largeurs, dièdre ou position des haubans.
Le dièdre est l’inclinaison des ailes vers le haut lorsqu’on regarde le planeur de face.

## Examiner le dessous

![Projection inférieure du modèle seul, montrant le patin, les roues et les haubans en vert.](../images/lot66/underside-model-only.png)

*Figure 3 — Modèle seul : aucune référence constructeur complète du dessous n’est superposée.*

Cette projection montre tous les groupes, même ceux qu’une surface opaque cacherait normalement.
Elle sert à situer les pièces. Elle ne remplace pas une image réaliste ni un plan du dessous.

## Reproduire les images

Depuis le dossier du dépôt :

```powershell
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/comparaison-a1
```

Le dossier contient les planches FR/EN et le rapport de calage.
La géométrie alpha.9 reste inchangée pendant ce diagnostic.
La comparaison complète de face et du dessous reste ouverte.

## Vérifier le rendu dans FlightGear

![Vue du dessus dans FlightGear, avec les coins coupés de l’empennage bien visibles.](../images/lot66/top.jpg)

*Figure 4 — Capture native alpha.9 dans FlightGear 2024.1.7. La perspective empêche une mesure directe sur le plan.*

Les vues [de face](../images/lot66/front.jpg) et [du dessous](../images/lot66/bottom.jpg) complètent cet examen.
Le [rapport de séance](../images/lot66/views-native.json) conserve les angles de caméra. Le processus créé est fermé.
