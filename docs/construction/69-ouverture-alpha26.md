# 69 — Contrôler l’ouverture après le moulage

[English](../en/construction/69-ouverture-alpha26.md)

**Public :** personnes qui vérifient le modèle. **But :** contrôler les commandes après alpha.26.

Le modèle reste en version 0.1.0-alpha.26. Aucun changement de géométrie ou de commande dans ce lot.
Le banc existant `tools/canopy_bench.py` a produit 30 captures : cinq positions, trois vues, avec et sans occupants.
Les 14 assertions natives réussissent : ouverture au sol, refus en vol, pause, répétition et fermeture notamment.
Les poses utilisent un moteur de vol nul. Elles ne constituent pas un essai en vol.

![Verrière à mi-course, vue extérieure sans occupants.](../images/lot93/exterieur-equipage-0-050.jpg)

La vue extérieure montre le déplacement du cadre. Elle ne mesure pas les jeux cachés.

![Vue cockpit à pleine ouverture : la verrière sort largement du cadrage.](../images/lot93/cockpit-equipage-1-100.jpg)

Le cadrage cockpit ne permet pas de vérifier tous les contacts. VIS-79D reste ouvert.
Prévoir une caméra orientée vers la charnière et les occupants avant de conclure.
Une première séance a produit une image vide, rejetée automatiquement. La seconde a fourni les 30 images.
Les deux séances FlightGear ont été fermées.

Le [rapport natif](../images/lot93/canopy-report.json) conserve les positions et les empreintes des captures.
Les dimensions et la course réelles restent celles à confirmer dans les étapes précédentes.
