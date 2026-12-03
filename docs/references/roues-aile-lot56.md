# EXT-47b · Roues de bout d'aile

**Public :** contributeurs qui vérifient les pièces et leurs dimensions.
**Date :** 2 décembre 2026. Plan préalable : `79b98d8`.

## Revenir au manuel

Source : *Schweizer SGS 2-33 and 2-33A Parts & Maintenance Manual*, copie locale du projet.
Voir son [identification et son empreinte](manuel-stations-369.md).
Les pages PDF 227 et 228, imprimées H18 et H19, ont été examinées visuellement.

H18 représente l'ensemble `33208D-27 WING TIP WHEEL ASSY`.
Il comporte une fixation supérieure, une boucle de ressort, une jambe oblique, un support et une petite roue.
La boucle appartient au ressort : elle ne doit pas être dessinée comme un anneau indépendant voisin.

| Repère H18 | Référence H19 | Désignation du manuel | Usage dans le modèle |
|---|---|---|---|
| 3 | 33204D-3 | Tube (Ref.) | Repère de fixation dans l'aile |
| 4 | 33401-55 | Coupler (Req.) | Liaison supérieure |
| 5 | 32234G-11 | Lug | Patte de fixation |
| 6 | 33208D-29 | Spring Weld Assy | Ensemble soudé du ressort |
| 7 | 33208D-31 | Spring | Boucle prolongée par la jambe |
| 8 | 22H237-17 | Bracket | Support de la roue |
| 9 | AN4-17A | Bolt | Axe de fixation |
| 12 | 1B220-1A | Wheel | Petite roue de bout d'aile |

Ces pages identifient les composants. Elles ne donnent pas de diamètre, de longueur, d'angle ni de station de montage exploitable.
Les numéros entourés du dessin sont des repères de pièces, pas des dimensions.
La quantité d'une pièce dans cette nomenclature décrit un ensemble ; elle ne prouve pas seule le nombre d'ensembles par appareil.
Les deux côtés demandés sont confirmés par les références photographiques du mainteneur.

## Pages voisines et limites

Les pages PDF 229 à 231 / H20 à H22 décrivent des variantes de patin, pas les roues d'aile.
Elles seront utiles pour revoir le patin ; elles ne servent pas à donner un diamètre aux petites roues.
Aucune cote de H18 n'est inventée à partir de l'échelle apparente de la page.
L'applicabilité exacte de cette configuration à chaque immatriculation photographiée reste à confirmer.


## Relevé photographique et choix de maquette — EXT-47b.2

Références locales : `exterieur-lot-01/796285661_122141951745348325_8930878974160415977_n.jpg`
et `exterieur-lot-01/Royal_Canadian_Air_Cadets_Schweizer_233_A.jpg`.
La première montre un support jaune ; la seconde montre un support bleu.
Le lot retient le support jaune de la photo de détail récente, sans prétendre confirmer la peinture actuelle de C-FYLP.

Les repères comparés sont les contours de la roue noire et de la boucle voisine.
Sur la vue sous l'aile, la roue mesure environ 23 pixels et la boucle environ 30 pixels.
Le rapport apparent est donc proche de 1,3. La perspective et le flou empêchent une mesure exacte.
H18 confirme la disposition générale : boucle, jambe oblique, support puis axe de roue.
Le dessin n'apporte aucune échelle absolue exploitable.

| Paramètre de maquette | Valeur choisie | Statut et incertitude |
|---|---:|---|
| Diamètre de roue | 0,090 m | Estimation visuelle ; ordre de grandeur, incertitude envisagée ±30 % |
| Largeur de roue | 0,030 m | Estimation ; arrière peu visible |
| Rayon de la boucle, au centre du métal | 0,055 m | Estimation de proportion, pas une cote constructeur |
| Diamètre du métal du ressort | 0,012 m | Estimation ; section réelle non confirmée |
| Distance latérale de fixation à l'axe du fuselage | 7,50 m de chaque côté | Placement provisoire près des bouts d'aile ; non mesuré |
| Centre de roue : x, z dans le modèle | 2,595 m ; 0,550 m | Estimation relative à la fixation sous l'aile |
| Inclinaison de la partie droite du ressort | Environ 40° sous l'horizontale du modèle | Estimation inspirée du dessin H18 |
| Épaisseur des côtés du support | 0,004 m | Estimation de maquette |

Le repère de construction est arrière, droite, haut, en mètres.
La fixation doit rencontrer la face inférieure du maillage d'aile actuel.
Les valeurs proposées ne définissent pas des pièces utilisables pour fabriquer ou réparer un appareil réel.
Les deux ensembles sont construits en miroir pour cette maquette ; cette symétrie reste une simplification explicite.
La face cachée du support et les petits éléments de fixation restent approximatifs.
Le raccord physique des contacts sera traité séparément dans DIM-53b.
