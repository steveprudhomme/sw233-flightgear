# 35 · Reconnaître les roues sous les ailes

[English](../en/construction/35-roues-aile.md) · Français

**Public :** débutant accompagné. **But :** retrouver les six pièces de chaque roue et comprendre leur contact avec le sol.

## Avant de commencer

Disposer du projet, de Python et de FlightGear 2024.1.7. Savoir ouvrir le planeur avec le lanceur habituel.
Consulter le [relevé du manuel et des photos](../references/roues-aile-lot56.md).

## Comprendre les pièces

Le ressort possède une boucle ronde. Sa tige descend en biais vers un support.
Le support porte le pneu, son moyeu central et son axe.
Le manuel de maintenance, pages H18–H19, décrit cet ensemble sous la référence 33208D-27.
Ces pages ne donnent pas ses dimensions. Les mesures utilisées restent des estimations.
Le pneu mesure ici 9 cm de diamètre et 3 cm de largeur.

![Schéma des pièces de la roue, montrant la boucle du ressort, la tige oblique et le pneu.](../images/lot56/schema.png)

*Figure 1 — Schéma produit à partir du maillage. Ce dessin n’est pas une capture FlightGear ni un plan coté du constructeur.*

## Observer les deux côtés

1. Ouvrir le planeur dans FlightGear.
2. Choisir une vue extérieure.
3. Regarder sous chaque extrémité d’aile.
4. Repérer la boucle, la tige, le support, le pneu, le moyeu et l’axe.
5. Fermer la séance de test après observation.

![Roue gauche vue de près dans FlightGear, avec sa boucle et sa tige oblique sous l’aile.](../images/lot56/roue-gauche.jpg)

*Figure 2 — Vue native du côté gauche. Le planeur est immobilisé en altitude pour observer les pièces.*

![Roue droite vue de près dans FlightGear, avec le pneu sous le support.](../images/lot56/roue-droite.jpg)

*Figure 3 — Vue native du côté droit. L’ombre de l’aile limite la lecture des couleurs.*

**Résultat attendu :** retrouver le même ensemble des deux côtés. La boucle rejoint la tige ; elle ne flotte pas seule.
Les gros plans valident la présence et la silhouette des pièces. Ils ne prouvent pas leur appui au sol.

## Vérifier le contact

Un point de contact indique au calcul de vol où le terrain touche le planeur.
L’ancien point se trouvait au bout de l’aile. Il laissait la nouvelle roue traverser le sol.
Les deux points suivent désormais le bas des pneus construits.
Les raideurs et les frottements restent des choix de simulation, sans mesure constructeur.

Pour une personne qui contribue au code, exécuter depuis la racine du projet :

```powershell
python -m unittest discover -s tests -p test_ground.py
python -m unittest discover -s tests -p test_wingtips.py
python -m tools.ground_bench --output bilan-roues.json
```

**Résultat attendu :** aucun échec de test. Les tests comparent le contact au dessin, vérifient la symétrie et observent le repos.
Le rapport contient aussi deux essais de déplacement sur terrain plat.
Les seuils de pénétration du test existant sont conservés.
Les quatre essais sur sol plat donnent une inclinaison finale proche de 10,18 degrés.
Les déplacements lancés à 5 nœuds s’arrêtent après environ 2,5 m.
Le pneu d’aile rigide conserve un résidu d’environ 4,7 mm sous le plan théorique.
Le ressort ne se déforme pas encore visuellement. Ce résultat ne représente pas une précision constructeur.

![Roue droite en appui sur la piste dans FlightGear ; le ressort reste rigide.](../images/lot56/appui-droit.jpg)

*Figure 4 — Appui droit observé à CYJN avec le calcul de vol actif, puis figé pour la capture. La caméra suit l’inclinaison de l’appareil.*

Le [relevé natif](../validation/roues-aile-natif-lot56.json) conserve l’inclinaison et la vitesse finale.
La vitesse est pratiquement nulle. L’essai natif ne mesure pas le résidu de quelques millimètres.
Les deux côtés sont testés par calcul ; seul l’appui droit dispose de ce gros plan natif.
La séance FlightGear a été fermée après la capture.

## Corriger et retrouver la preuve

Si une roue manque, vérifier que FlightGear charge le paquet reconstruit.
Si elle traverse le sol, vérifier ensemble le maillage et les coordonnées physiques.
Ne pas déplacer uniquement l’image pour cacher un défaut de contact.

Le [rapport des quatre essais au sol](../validation/roues-aile-sol-lot56.json) conserve les valeurs calculées par JSBSim.
Le [relevé des sources](../references/roues-aile-lot56.md) distingue les références du manuel et les estimations.
Les photos montrent plusieurs couleurs de support ; la peinture choisie reste provisoire.
La déformation du ressort et les terrains irréguliers ne sont pas validés.
L’acceptation visuelle de la verrière reste ouverte.

**Documentation :** textes alternatifs, légendes et commandes relus. Essai avec un lecteur débutant et audit de la page publiée : non testés.
