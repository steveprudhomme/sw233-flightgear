# 38 · Raccorder l’aile au dos du fuselage

[English](../en/construction/38-profil-arriere.md) · Français

**Public :** personne qui vérifie la forme du modèle.
**But :** suivre la ligne droite du dos arrière sans créer de trou à la jonction de l’aile.

## Avant de commencer

Disposer du projet, de Python avec Pillow et du manuel fourni.
Pour vérifier la vue native, disposer aussi de FlightGear et de ses données.
La corde est la distance entre les bords avant et arrière de l’aile.
La dérive désigne ici le contour vertical de la queue, encore regroupé avec sa gouverne.

## Comprendre le choix

Le dessin A12 montre un dos arrière presque horizontal dans sa vue de profil.
Le modèle précédent raccordait ce dos à un bord arrière d’aile trop haut dans la superposition.
Abaisser seulement le fuselage aurait séparé les deux surfaces.

Le candidat tourne donc l’ensemble des ailes de 10 degrés dans les axes de maquette.
Cet angle est une estimation visuelle du dessin A12. Ce n’est pas une incidence certifiée par le constructeur.
Les pages consultées ne donnent pas de cote d’angle suffisante pour confirmer cette valeur.
Les réglages aérodynamiques du modèle de vol restent inchangés.

La rotation conserve les distances dans chaque aile. La projection horizontale de la corde devient plus courte.
La corde maximale reste environ 1,524 m ; l’envergure reste 15,5448 m.
La dérive suit un contour estimé sur A12, recoupé avec G1.
Le bord arrière de l’empennage horizontal porte maintenant la longueur totale de 7,8486 m.

## Observer la correction

1. Ouvrir l’[état précédent](37-nez-patin.md).
2. Suivre la ligne supérieure du fuselage derrière l’aile.
3. Comparer le haut et le bord arrière de la dérive.

![Superposition A12 après correction : le dos arrière suit une ligne droite proche du dessin ; la dérive est plus haute et son contour plus proche.](../images/lot60/a12-profile-fr.png)

*Figure 1 — Projection du maillage alpha.6. Les centres des roues et l’échelle sont identiques à ceux des ateliers précédents.*

Pour recréer cette image depuis le dossier du projet :

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-arriere
```

Le résultat doit montrer une jonction continue entre l’aile et le dos arrière.
Si une cassure apparaît, vérifier le paquet et la recette avant de retoucher le dessin de comparaison.

## Vérifier les pièces liées

Les habillages gris et les bandes bleues suivent le profil tourné de l’aile.
Les fixations des haubans, les aérofreins et leurs pivots suivent aussi cette correction.
Les roues d’aile et leurs contacts au sol sont déplacés ensemble.
Le fond du fuselage, le patin et les centres des deux roues centrales restent inchangés.

![Modèle alpha.6 dans FlightGear, verrière fermée et deux occupants visibles.](../images/lot60/crew-confirmed-0.jpg)

*Figure 2 — Vue native dans FlightGear 2024.1.7. Cette vue comporte de la perspective.*

![Même modèle avec verrière ouverte, aile et vitrage central raccordés.](../images/lot60/crew-confirmed-100.jpg)

*Figure 3 — Position ouverte imposée pour l’inspection géométrique. Cette vue ne démontre pas une ouverture autorisée en vol.*

Les 122 tests locaux passent. La reconstruction du tutoriel produit les mêmes sources.
Les tests vérifient les surfaces fermées, la corde réelle et les contacts sous les pneus exportés.
Ils vérifient aussi que les fixations des roues croisent la peau de l’aile.
Les 14 assertions de commande de verrière passent dans FlightGear.
Trois vues natives montrent la verrière fermée, à mi-course et ouverte, avec les occupants visibles.
La séance créée pour ces captures est fermée.


Le roulage sur la rampe de 25 degrés comporte 180 mesures : 104 en contact et 76 en l’air.
Aucun recours au calcul de secours n’a été observé. Le résidu visuel du pneu reste entre −0,00000061 et +0,00000021 m.
Ce résidu mesure l’alignement calculé, pas la précision physique réelle du pneu. La séance de roulage est fermée.

## Limites à garder visibles

La hauteur totale constructeur de 2,8321 m reste à vérifier avec une assiette et des extrémités définies.
Le nez dépasse encore le dessin après calage. L’origine longitudinale absolue reste à confirmer.
Une projection de toutes les ailes peut masquer le profil exact de leur racine.
Le gouvernail de direction n’est pas encore séparé de la dérive dans ce maillage.
La silhouette complète, les reflets et le raccord de texture demandent encore une acceptation visuelle.
Aucune conformité dimensionnelle complète n’est annoncée.

## Retrouver les références

- A12, page PDF 20 : profil et stations. A1, page PDF 10 : disposition générale.
- C1, page PDF 52 : structure et stations ; le dessin ne décrit pas toute la peau extérieure.
- G1, page PDF 180 : variantes d’empennage vertical ; dimensions du contour encore estimées.
- [Calage et empreintes](../images/lot60/registration.json).
- [Compte rendu natif](../images/lot60/crew-confirmed.json).

**Version de travail :** 0.1.0-alpha.6 ; aucune nouvelle publication officielle.
Essai de lecture avec un débutant et audit d’accessibilité de la page publiée : non réalisés.

[Relevé du roulage / Rolling measurements](../images/lot60/rolling-results.json).
