# 37 · Corriger le nez et le patin

[English](../en/construction/37-nez-patin.md) · Français

**Public :** personne qui vérifie le modèle. **But :** comparer le nez, le seuil et le patin au dessin A12.

## Avant de commencer

Disposer du projet, de Python avec Pillow et de FlightGear pour la vérification native.
Le patin est la semelle placée sous le nez. Le seuil est le bord inférieur de la verrière.

## Comprendre la correction

Le dessin A12 guide la silhouette. Les pages H20 à H22 montrent les variantes du patin et ses appuis.
La page H21 donne quatre blocs. Elle ne fournit pas toutes les dimensions nécessaires à cette reconstruction.
Les valeurs ci-dessous sont donc des estimations du modèle, pas des cotes constructeur.

| Élément | Correction du modèle |
|---|---|
| Nez | Fond et dessus remontés ; courbe avant affinée |
| Début du vitrage | Position x déplacée de 0,70 m à 0,95 m |
| Seuil avant | Hauteur z de 0,28 m au début du vitrage |
| Patin | Semelle courbe de x = 0,60 m à x = 2,25 m |
| Section de semelle | Largeur de 0,10 m ; épaisseur de 0,018 m |
| Appuis | Quatre blocs rejoignent la coque |
| Contacts au sol | Six points suivent le dessous de la semelle |
| Pieds du pilote avant | Relevés de 0,13 m ; bassin, tête et mains conservés |

Les coordonnées x vont vers la queue ; z va vers le haut. Elles sont exprimées dans le repère du modèle.
La longueur totale, l’envergure et les stations des roues restent inchangées.
Le déplacement des pieds est une estimation de posture. Il ne valide pas la position des palonniers.

## Comparer les images

1. Ouvrir la comparaison avant correction de l’[atelier 36](36-comparaison-a12.md).
2. Observer la superposition suivante avec les mêmes repères et la même échelle.
3. Suivre le seuil et la semelle sous le nez.

![Superposition après correction : le seuil remonté et le patin courbe suivent mieux le dessin noir ; le dos arrière et la dérive restent différents.](../images/lot58/a12-profile-fr.png)

*Figure 1 — Projection du maillage après correction du nez et du patin. Cette image ne provient pas de FlightGear.*

Pour refaire la comparaison depuis le dossier du projet :

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-patin
```

## Vérifier les repères des pilotes

A12 donne les centres de gravité des pilotes aux stations 43,80 et 74,70 pouces.
Avec le bord avant actuel de l’aile comme référence, leurs positions x sont 1,417484 m et 2,202344 m.
Ces repères servent à contrôler la disposition générale. Ils ne donnent pas directement le contour des sièges.
Les positions des masses dans le modèle de vol demandent encore une vérification de leur origine commune.
Aucune masse ni station physique de pilote n’est modifiée par ce lot.

## Vérifier et corriger

Les 122 essais locaux passent, y compris la reconstruction du tutoriel et les dégagements des occupants.
Les cinq essais de contact au sol passent avec la semelle courbe.
Les essais natifs et leurs images sont consignés après la vérification du paquet complet.

Si le résultat diffère, refaire le paquet depuis les recettes du tutoriel.
Ne pas modifier directement le maillage généré pour masquer un écart.
Le nez dépasse encore légèrement le dessin après calage des roues. Le raccord arrière et la dérive restent à corriger.
L’acceptation visuelle de l’ensemble reste ouverte.

## Retrouver les preuves

- Manuel de maintenance fourni : A12, page PDF 20 ; H20 à H22, pages PDF 229 à 231.
- [Méthode et incertitude du calage](36-comparaison-a12.md#comprendre-le-calage) : pointage estimé à quatre pixels.
- [Paramètres de superposition](../images/lot58/registration.json).
- Recettes : `tools/airframe_geometry.py`, `tools/crew.py` et ateliers 02, 03, 04, 20, 21 et 24.

**Version de travail :** 0.1.0-alpha.5. Il ne s’agit pas d’une publication officielle.
Lecture avec un débutant et audit d’accessibilité de la page publiée : non réalisés.

## Observer dans FlightGear

![Profil du modèle corrigé dans FlightGear ; le patin courbe se trouve sous le nez.](../images/lot58/native-after.jpg)

*Figure 2 — Paquet alpha.5 dans FlightGear 2024.1.7. La vue native comporte de la perspective.*

![Verrière ouverte dans FlightGear avec les deux occupants visibles.](../images/lot58/crew-confirmed-100.jpg)

*Figure 3 — Position ouverte imposée pour contrôler la géométrie. Cette capture en altitude ne démontre pas une ouverture autorisée en vol.*

Les 14 assertions natives de commande passent. Trente vues contrôlent cinq positions statiques de la verrière.
Dans cette séance sans calcul de vol, les masses absentes masquaient les personnages malgré la case d’affichage active.
Deux captures complémentaires renseignent les masses et confirment la présence des deux occupants.
Ces images ne mesurent ni le temps d’ouverture ni le centrage physique.
Les processus FlightGear créés pour ces captures ont été fermés.

### Essai de roulage

Le cas 2 du banc utilise une pente longitudinale de −25 degrés. Il ne représente pas une piste utilisable.
L’essai produit 180 échantillons : 105 avec contact mesuré et 75 en l’air ; aucun recours au calcul de secours.
Le résidu calculé du pneu reste entre −0,00000061 m et 0,00000021 m pendant les contacts mesurés.
Ce résidu vérifie le raccord visuel du pneu ; il ne mesure pas la précision réelle du terrain ou du patin.
[Résultats](../images/lot58/rolling-results.json) et [configuration](../images/lot58/rolling-case.json). La séance est fermée.
