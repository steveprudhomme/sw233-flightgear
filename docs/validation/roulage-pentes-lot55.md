# DIM-53d · Roulage sur pente — lot55

[English](../en/validation/roulage-pentes-lot55.md) · Français

**Public :** contributeurs connaissant les coordonnées et les outils Python.
**Date :** 2 décembre 2026. **FlightGear :** 2024.1.7. **Version :** 0.1.0-alpha.4 non publiée.
Plan préalable : `19c3da8`. Correction : `8e4c338`.

## Résultat et cause

Le programme actualisait le pneu toutes les 0,05 seconde.
Le contact physique pouvait changer avant l'actualisation suivante du dessin.
La roue restait alors trop basse au premier contact, ou trop haute après un rebond.
La correction actualise le déplacement une fois par image.
Elle conserve le calcul géométrique, les dimensions et les forces de simulation.

| Rampe | Pénétration maximale avant | Pénétration maximale après | Vitesse maximale après |
|---|---:|---:|---:|
| Descente longitudinale, 25° | 74,970 mm | < 0,001 mm | 16,32 nœuds |
| Montée initiale, 25° | 47,254 mm | < 0,001 mm | 9,72 nœuds |
| Travers, 25° | 36,893 mm | < 0,001 mm | 4,98 nœuds |
| Horizontale | Non répétée dans ce lot | < 0,001 mm | 4,95 nœuds |
| Travers opposé, 25° | Non répétée dans ce lot | < 0,001 mm | 4,99 nœuds |
| Deux axes, +20°/+20° | Non répétée dans ce lot | < 0,001 mm | 14,79 nœuds |
| Deux axes, −20°/−20° | Non répétée dans ce lot | < 0,001 mm | 7,78 nœuds |

Ces nombres comparent le déplacement affiché avec les sommets du pneu projetés sur le plan mesuré.
Ils ne mesurent pas la précision d'un pneu réel.
L'écart absolu maximal après correction est d'environ 0,00056 mm.
Les sept essais corrigés donnent un déplacement nul pendant tous les échantillons sans contact.
L'ancien paquet gardait parfois un déplacement résiduel : jusqu'à 48,60 mm sur les cas comparés.

## Protocole

- Ancien paquet : source `45c3b50`, correction du lot54.
- Nouveau paquet : même source, avec `gear.nas` actualisé à chaque image et ses commentaires bilingues.
- Scène : sept plans quadrillés de 50 m sur 50 m, altitude centrale de 60 m, air calme.
- Départ : position centrale, vitesse nulle, inclinaison imposée par le plan ; évolution physique JSBSim ensuite libre.
- Impulsion : 8,4 pieds par seconde après 0,5 seconde de simulation.
- Durée : trois secondes, relevées à chaque début d'image ; l'état observé appartient à l'image achevée.
- Oracle indépendant : projection des sommets AC3D du pneu, sans recopier la formule Nasal.
- Capture : horloge arrêtée à la fin du relevé ; image native non retouchée.
- Fin de séance : fermeture du processus créé par le lanceur, y compris après une erreur.

Les essais corrigés contiennent 176 à 181 échantillons chacun.
Les instants sans contact sont comptés séparément des contacts mesurables.
Le planeur peut rebondir ou reculer ; une vitesse au sol ne prouve pas un roulement sans glissement.
Les coordonnées permettent de vérifier son déplacement et les limites du parcours.
L'origine reste à moins de 15,36 m du centre des rampes. Aucun parcours n'atteint le bord situé à 25 m.

Les essais exploratoires avec une horloge laissée en pause ont été écartés.
Les premières captures prises avec une horloge encore active après le relevé ont aussi été écartées.
Le protocole final arrête explicitement `/sim/freeze/clock` avant la capture.

## Images et données

Voir l'[atelier 34 illustré](../construction/34-roulage-pentes.md).
Les captures publiées montrent les cas horizontal et longitudinaux du protocole final.
Les vues latérales tentées étaient masquées par l'aile ou la rampe ; elles ne constituent pas une preuve visuelle exploitable.
Leurs mesures natives restent disponibles dans les [données intégrales](roulage-pentes-lot55.json).

## Contrôles et limites

Les 90 tests locaux passent, dont le contrôle de fermeture du processus après réussite ou erreur.
La recette de l'atelier 32 reconstruit exactement le fichier Nasal livré.
Les [contrôles natifs complémentaires](roulage-controles-lot55.json) passent : 34 calculs de pente, 24 calculs sur sol plat et 14 contrôles de verrière.
Le contrôle des sources et des signatures de commits passe. Le suivi GitHub est indiqué au ROADMAP.

La mesure locale suppose une surface plane sous les cinq sondes.
Ce lot ne valide pas les pierres, les trous, les bordures ni un changement brutal de pente.
Le pneu reste rigide ; les ressorts et frottements restent des estimations de simulation.
Les appuis de bout d'aile restent provisoires, avant EXT-47b et DIM-53b.
La silhouette de verrière reste soumise à la validation du mainteneur.

## Références et rédaction

La page PDF 20 / A12 du manuel de maintenance a été relue pendant ce lot.
Elle confirme les stations 66,34, 88,75 et 285,0 pouces dans l'exemple de l'appareil 369.
L'entraxe principal–roulette vaut 196,25 pouces, soit 4,98475 m.
Elle ne confirme ni le rayon de 0,245 m ni la demi-largeur de 0,075 m du pneu modélisé.
Les angles des rampes sont des choix de test ; ils ne représentent pas des réglages constructeur.
Voir l'[identification du manuel et ses limites](../references/manuel-stations-369.md).

La [documentation FlightGear sur les signaux](https://wiki.flightgear.org/Using_listeners_and_signals_with_Nasal)
décrit le signal de début d'image et l'usage d'un délai nul pour une boucle par image.

Les images ont une légende et un texte alternatif. Les commandes restent copiables.
L'essai du tutoriel avec un enfant et l'audit d'accessibilité de la page publiée restent non réalisés.
Aucune conformité globale aux normes demandées n'est annoncée.
