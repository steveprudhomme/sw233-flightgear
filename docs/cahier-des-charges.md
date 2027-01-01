# Cahier des charges SW233 — modèle de vol et instrumentation

[English](en/cahier-des-charges.md) · [Feuille de route](../ROADMAP.md)

Le mainteneur et la personne qui vérifie le simulateur utilisent ces exigences pour choisir et tester une correction. Elles complètent les objectifs existants du projet. Les essais décrits ici se déroulent en simulation.

## REF-233 — Choisir la source selon la question

| Question | Référence à privilégier | Vérification préalable |
|---|---|---|
| Géométrie, débattements, limites | Manuel Schweizer applicable, fiche de type et suppléments | Vérifier modèle (2-33 ou 2-33A), numéro de série, révision et modifications. La version A a une direction différente. |
| Masse et centrage | Dernière fiche de pesée et liste d’équipement de l’exemplaire visé | Relever le repère, le sens des bras, les unités, les occupants et le lest. Identifier toute masse hypothétique. |
| Performances de la flotte canadienne | Instructions des Cadets, figures 4-1 à 4-3 | Associer vitesse et taux de chute au chargement et à la position des aérofreins. |
| Tableau de C-FYLP | Photo datée et lisible ou fiche d’équipement de cet appareil | Relever unités, graduations, modèle de variomètre et présence de radio. Une photo de flotte illustre une configuration possible. |

Pour chaque valeur, consigner titre, édition, page ou figure, variante, unité et conditions. Vérifier la lisibilité et l’intégralité des scans. Si deux sources divergent, consigner les deux valeurs et leur domaine d’application. Garder la cible ouverte tant que l’écart reste inexpliqué.

## Ce qu’apportent les autres simulateurs

| Famille | Conclusion pour SW233 |
|---|---|
| FlightGear historique et FS98 Captain Slug | Deux fichiers de vol FS98 distincts. Le panneau à visibilité accrue appartient à la filiation du modèle FlightGear. Le netto FlightGear lit le vent vertical. Le fil de laine fournit un exemple de réponse au dérapage. |
| Piper FS2004 v1a/v1c, adaptation FSX initiale et paquet RCAC | Fichier de vol standard identique dans les quatre distributions. Les éditions FS2004 offrent aussi une variante VET de lancement. Comparer fil, bille et variomètre à énergie totale. La livrée USAFA apporte une référence visuelle seulement. |
| Piper FSX v2cx et Prepar3D v4 | Les configurations déclarent 190 pi² et 4 040 lb au maximum. Garder les dimensions et masses documentées du planeur cible. |
| GrandSkies 614 MSFS 2020, alpha 0.1.143 | L’archive du planeur contient 612 lb à vide, 1 080 lb au maximum, 219,5 pi², 51 pi et 952 lb au chargement par défaut. Comparer radio FSG71M, fil 3D et postes tandem. Compatibilité MSFS 2024 à vérifier. |
| X-Plane 8.64 v1.02 et bêta XP12 | Profil d’aile à améliorer selon l’auteur de la v8. Conversions XP9–11 rapportées. Les 22:1 de la fiche XP12 sont une description. Fichiers ACF et polaires natives non vérifiés. |

## FDM-233 — Essais avant réglage du modèle de vol

1. **Reproduire le point initial.** Utiliser la révision `a367856`, JSBSim 1.3.3, 1 000 pi, air calme, aérofreins rentrés, 610 lb à vide et 180 lb au siège avant. À 45 mph de vitesse calibrée en entrée du solveur, l’essai antérieur donne 12,01:1, 333 pi/min de descente et −0,94 de commande de profondeur normalisée. Consigner aussi le débattement réel et la position du compensateur. À 38 mph solo et à 50 mph avec 215 lb par siège, le solveur n’a pas trouvé d’équilibre accepté. Conserver ces échecs dans les résultats.

2. **Contrôler la mécanique.** Calculer le centrage de chaque chargement dans le repère du manuel. Au neutre et aux butées, comparer commande, angle JSBSim et angle 3D. Vérifier profondeur ±23°, ailerons 38° vers le haut et 18° vers le bas, direction ±30° (tolérance documentaire ±2°). SW233 commande environ 20,1° de direction. Vérifier les deux panneaux d’aérofreins séparément, 85° supérieur et 75° inférieur (±5°).

3. **Tracer la polaire**, la courbe de chute en fonction de la vitesse. En vol rectiligne stabilisé, balayer plusieurs vitesses de part et d’autre des repères ci-dessous. Enregistrer vitesse indiquée, calibrée et vraie, altitude, masse, centrage, incidence, commande de profondeur, finesse et chute. En air calme, calculer aussi la finesse par distance horizontale divisée par perte d’altitude. Fixer avant l’essai les critères de stabilité, la durée de mesure et les tolérances selon la précision des sources. Signaler les commandes en butée et les points sans équilibre.

| Cas Cadets | Meilleure finesse | Chute minimale | Décrochage en vol horizontal |
|---|---|---|---|
| Solo, 790 lb | 23:1 à 45 mph | 156 pi/min à 38 mph | 34 mph |
| Biplace, 1 040 lb | 23:1 à 50 mph | 186 pi/min à 42 mph | 38 mph |
| Biplace, 1 080 lb, variante applicable | 23:1 à 52 mph | 192 pi/min à 42 mph | 39 mph |

4. **Isoler les aérofreins et le décrochage.** Refaire les points à vitesse égale, aérofreins rentrés puis entièrement sortis. À 50 mph, la figure 4-2 donne 566 pi/min et 7,7:1 avec aérofreins sortis. Vérifier les conditions du tableau. Mesurer le décrochage dans une séquence dynamique distincte. Vérifier d’abord centrage et moment de tangage avant de proposer une variation de traînée.

## INS-233 — Essais avant modification des instruments

- **Sur banc.** Comparer valeur injectée, propriété FlightGear et lecture photographiée. Vérifier l’anémomètre à 34, 38, 45 et 50 mph, y compris la conversion depuis les nœuds. À altitude constante, changer le calage de l’altimètre. Faire franchir le nord au compas dans les deux sens. Pour l’indicateur vertical, appliquer zéro puis des échelons positifs et négatifs et relever l’unité, le signe et le temps de réponse.

- **En vol simulé.** Rejouer les planés du banc JSBSim dans FlightGear. Comparer perte d’altitude par minute et cadran du VSI (indicateur de vitesse verticale). Pour identifier un variomètre à énergie totale, comparer une variation de vitesse en air calme à un vol stabilisé en ascendance. Un netto idéal indique environ zéro en air calme malgré la descente du planeur. Si le fil de laine est présent, vérifier le centrage, le sens en glissade à gauche et à droite et la réponse à faible vitesse. Si un instrument est absent, consigner ce fait et définir l’essai d’acceptation avant de le créer.

## REV-233 — Critère de décision

Archiver pour chaque essai le commit, les versions, les conditions, les commandes ou le scénario, le journal brut, la capture utile, la source, la cible, la mesure et l’écart. Classer chaque résultat comme reproduit, divergent ou indéterminé. Un échec de calcul reste indéterminé pour la performance réelle. Si la référence ou la mesure manque, reporter la correction concernée. Pour chaque correction justifiée, modifier une cause à la fois et répéter les mêmes essais.

## Références

- [Schweizer — SGS 2-33 / 2-33A, manual and type certificate data sheet](https://flsc.org/wordpress/wp-content/uploads/2023/01/POH_Schweizer_2-33.pdf)
- [Cadets — A-CR-CCP-402/MB-001, §1.12, fig. 1-3, 4-1, 4-2, 4-3](https://www.bc-aircadetleague.com/wp-content/uploads/2017/06/403-manual-en-acgp-2-33-aois-2017.pdf)
- [FGAddon r22056](https://svn.code.sf.net/p/flightgear/fgaddon/!svn/bc/22056/trunk/Aircraft/sgs233/) · [FS98](https://simviation.com/fsgliders_4.htm) · [Piper](https://www.fsglider.de/p_sg4_e.htm) · [GrandSkies 614](https://drive.google.com/file/d/1JLHXxfJIGtpR_dHtWKgDRJFJXV37y326/view)
- [XP8](https://forums.x-plane.org/profile/7106-lance/content/?type=downloads_file) · [XP12](https://forums.x-plane.org/files/file/98645-schweizer-2-33a-beta/)
