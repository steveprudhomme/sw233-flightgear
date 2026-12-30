# 77 — Relier le câble au crochet

[English](../en/construction/77-crochet-nez.md) · [Diagnostic précédent](76-alignement-cable.md)

**Public :** personnes qui vérifient le modèle. **Version :** 0.1.0-alpha.33.
Le plan VIS-81.5 a été commité sous `4e34f47` avant la construction.

## Géométrie et limites

Le montage D44 du manuel de maintenance distingue le crochet principal et le crochet de centrage optionnel.
Nous ajoutons une représentation simplifiée du crochet principal et un support pénétrant la coque.
Le tube de manutention reste séparé. Le crochet de centrage optionnel reste absent.
Les variantes de D46 dépendent du numéro de série ; cette forme ne reproduit pas une variante certifiée.

Toutes les dimensions suivantes sont **estimées** dans le repère du modèle : x arrière, y droite, z haut, en mètres.

| Élément | Valeur |
|---|---|
| Centre de courbure du crochet | x 0,570 ; y 0 ; z −0,425 |
| Rayon de courbure | 35 mm |
| Rayon de section | 10 mm |
| Support | x 0,605 ; z −0,425 à −0,385 ; rayon 18 mm |
| Raccord du câble | x 0,535 ; y 0 ; z −0,425 |

Le crochet forme un demi-cercle fermé aux deux extrémités. Son ouverture reste visible après largage.
La pièce est statique : nous ne simulons pas encore son bras, son ressort ni l’anneau réel du câble.
Le point de force du treuil et celui du remorquage aérien utilisent le même raccord estimé.
Ce déplacement modifie aussi leur bras de levier dans la simulation ; les performances de lancement restent non validées.

## Vérifier le résultat

![Gros plan FlightGear : le câble blanc rejoint maintenant l’extrémité du crochet sous le nez.](../images/lot116/rear-attached.jpg)

Figure 1 — Raccord du câble natif au crochet, avant largage.

![Même vue après largage : le crochet reste fixé sous la coque et le câble est parti.](../images/lot116/rear-released.jpg)

Figure 2 — Après largage arrière. Le tube de manutention reste visible plus haut.

FlightGear 2024.1.7 a calculé 60,53 lb avant le largage arrière et 60,51 lb avant le largage avant.
Chaque commande a ramené la traction à zéro, toujours nulle une seconde après.
Le contact au sol est resté vrai. La séance a été fermée.
Le [rapport natif](../images/lot116/report.json) contient les coordonnées et les empreintes des quatre captures.
Le raccord du câble aérien en vol et le mécanisme détaillé restent à vérifier.

## Reproduire

1. Reconstruire le paquet avec les recettes actualisées du tutoriel.
2. Exécuter l’[essai rapproché du câble](76-alignement-cable.md) avec ce nouveau paquet.
3. Comparer le raccord avant et après largage dans les images produites.

Les recettes de géométrie et de vol définissent ensemble la pièce et le point de traction.
Ne pas déplacer uniquement le dessin du câble pour masquer un défaut du point de force.
