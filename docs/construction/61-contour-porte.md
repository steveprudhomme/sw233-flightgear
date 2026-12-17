# 61 — Corriger le contour inférieur de la porte

[English](../en/construction/61-contour-porte.md)

**But :** remplacer le contour en U par le triangle visible dans le manuel et les photos.
Cette fiche s’adresse aux contributeurs. Plan préalable : `b6a53f7`. Candidat : **0.1.0-alpha.21**.

## Partir des références

L’[atelier 60](60-releves-porte.md) distingue la porte droite de la fenêtre gauche.
Les planches E1 et E4 montrent une partie inférieure triangulaire, reliée au seuil et au montant avant.
Les photos annotées du mainteneur confirment cette forme. Les variantes de revêtement et de verrou restent distinctes.

![Avant : le contour inférieur bleu descend des deux côtés et forme un U sous le triangle noir du manuel.](../images/lot85/before/e4-door-fr.png)

![Après : le contour bleu rejoint le triangle du dessin E4. Le vitrage reste inchangé au-dessus.](../images/lot85/overlay/e4-door-fr.png)

Les deux images gardent les mêmes repères de calage. Les [données avant](../images/lot85/before/door-survey.json) et [après](../images/lot85/overlay/door-survey.json) conservent les empreintes.
E4 est une illustration de pièces, sans cote totale de porte. Sa projection ne permet pas une mesure dimensionnelle exacte.

## Poser la ligne sur la coque

La pointe est située 430 mm sous le seuil avant. Cette profondeur est une estimation graphique, pas une cote constructeur.
Elle se trouve vers x = 1,840 m et z = −0,204 m dans le repère du modèle.
Le coin arrière rejoint le seuil vers x = 2,490 m et z = 0,205 m.
L’axe x augmente vers la queue ; l’axe z augmente vers le haut.

Le contour suit les facettes de la coque déjà transformée. Une facette est une petite surface du modèle.
La projection calcule la position latérale sur chaque triangle de cette surface.
Elle évite de réutiliser les anciennes largeurs, qui plaçaient une partie du contour sous la peinture.

Le joint conserve un rayon estimé de 2,5 mm. Son centre dépasse le flanc de 3 mm.
Les segments mesurent au plus 20 mm dans le plan de profil. Ce découpage suit la courbure sans changer la coque.
Les fonctions `right_shell_y` et `build_enclosure` portent cette recette dans `tools/airframe_geometry.py`.
Le code complet figure aussi dans l’[atelier 24](24-formes-avant.md).

Le faux contour inférieur gauche est retiré. La fenêtre gauche reste présente.
La [comparaison des groupes](../images/lot85/geometry-diff.json) confirme que les 113 autres groupes sont inchangés.
Cela comprend la coque, les vitrages, les ailes et les pièces mobiles de verrière.

## Vérifier dans FlightGear

Deux séances utilisent les paquets complets alpha.20 et alpha.21 dans FlightGear 2024.1.7.
Chaque séance produit huit vues : deux côtés, avec ou sans occupants, verrière fermée ou ouverte.
Les caméras et l’éclairage sont identiques. Le moteur de vol est désactivé pour cette comparaison statique.

![Gros plans FlightGear : ancien contour presque masqué dans la partie bleue ; nouveau triangle visible sur le flanc jaune.](../images/lot85/native-comparison-fr.png)

Les vues droites montrent le triangle raccordé au seuil. Les vues gauches ne montrent plus de faux panneau inférieur.
La forme correspond au détail triangulaire des photos du mainteneur ; aucune calibration photographique en mètres n’est annoncée.
Le hauban masque encore une partie du bord arrière dans cette vue de profil.
Les [captures du candidat](../images/lot85/native/report.json) et les [captures précédentes](../images/lot85/native-before/report.json) sont archivées.
Les deux processus FlightGear ont été fermés après capture.

## Refaire les contrôles

Prérequis : Python et les dépendances de développement. Depuis la racine du dépôt :

1. Vérifie la projection et la disposition de la porte.

```powershell
python -m unittest discover -s tests -p test_rear_door.py -v
```

2. Reconstruis le tutoriel dans un dossier neuf.

```powershell
python -m tools.check_workbook build/door-outline-workbook
```

Depuis alpha.22, le premier contrôle doit réussir quatre tests. Le second doit annoncer une reconstruction identique aux sources livrées.

## Ce qui reste à réaliser

Cette correction concerne le contour fermé. La coque n’est pas encore découpée et la porte reste fixe.
Il faut encore séparer panneau, vitrage et cadre, puis établir la course avant d’ajouter une commande au sol.
Les charnières, le verrou et les dégagements en mouvement demanderont leurs propres vérifications.
La fidélité visuelle globale reste soumise à la revue du mainteneur.
