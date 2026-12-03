# 41 · Séparer le gouvernail de direction

[English](../en/construction/41-gouvernail.md) · Français

**Public :** personne qui vérifie les commandes visuelles du planeur.
**But :** distinguer la partie fixe de la queue de sa partie mobile.
**Prérequis :** paquet alpha.9 et FlightGear pour reproduire les vues.

## Reconnaître les pièces

La dérive est la partie verticale fixe. Le gouvernail de direction est la partie mobile derrière elle.
Sa partie supérieure dépasse vers l’avant : c’est le bec de compensation.
Le manuel de maintenance montre cette séparation sur G1, page PDF 180.
La photo de queue fournie montre le gouvernail bleu et la dérive jaune.
La position exacte de la charnière reste estimée. Le contour extérieur au neutre reste celui du candidat alpha.8.

Le nouveau maillage comporte un objet fixe et un objet mobile formé de deux faces.
La partie supérieure et la pale arrière tournent ensemble autour d’un axe incliné.
Le programme de peinture copie la rotation du modèle principal. La grille de contrôle utilise aussi cette rotation.

## Comparer les positions

1. Observer la pièce bleue sur la vue au neutre.
2. Comparer sa position sur les deux autres vues.
3. Vérifier que la pièce jaune reste fixe.

![Gouvernail bleu au neutre, derrière la dérive jaune.](../images/lot65/paint-0.jpg)

*Figure 1 — Vue native dans FlightGear 2024.1.7 ; géométrie et couleur provisoires.*

![Gouvernail dévié à gauche, partie supérieure et pale arrière déplacées ensemble.](../images/lot65/paint--35.jpg)

*Figure 2 — Position effective imposée de −0,35 rad, soit environ −20,05 degrés.*

![Gouvernail dévié à droite, dérive fixe conservée.](../images/lot65/paint-35.jpg)

*Figure 3 — Position effective imposée de +0,35 rad, soit environ +20,05 degrés.*

## Vérifier la portée du test

La capture impose la propriété de position effective avec un modèle de vol nul.
Elle contrôle le rendu des trois positions dans trois modes : original, peinture et grille.
Elle ne vérifie pas toute la chaîne depuis un palonnier réel.
Le [rapport natif](../images/lot65/rudder-native.json) conserve les neuf positions et le paquet utilisé. La séance est fermée.

Les contrôles locaux vérifient la surface totale, les deux points de charnière et le déplacement vers la droite.
Ils vérifient aussi la copie exacte de la rotation sur les surfaces peintes.
Pour lancer les contrôles ciblés depuis le dépôt :

```powershell
python -m unittest discover -s tests -p test_rudder_geometry.py
python -m unittest discover -s tests -p test_livery_surfaces.py
```

## Distinguer prototype et constructeur

A2, page PDF 9 du manuel, donne 30 degrés à gauche et à droite, avec une tolérance de 2 degrés.
Le modèle de vol garde sa limite historique de 0,35 rad, soit environ 20,05 degrés.
La rotation visuelle suit cette position effective. Cette étape ne corrige pas encore la butée du modèle de vol.
Les coefficients aérodynamiques restent inchangés. La limite constructeur exige un lot séparé avec essais de vol.
Le maillage reste mince : épaisseur, charnières détaillées et câbles ne sont pas reproduits ici.

**Version de travail :** 0.1.0-alpha.9. Acceptation visuelle et validation de vol restent ouvertes.
Essai avec un lecteur débutant et audit d’accessibilité publié : non réalisés.

Les 125 tests ont réussi. Après la mise en forme finale, les 15 tests ciblés et le contrôle de style ont réussi.
