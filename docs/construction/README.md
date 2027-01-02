# Fabrique ton Schweizer, du cahier de mesures au film

[English](../en/construction/README.md) · Français

**Tu commences avec un dossier vide.** À la fin tu auras fabriqué les deux ailes, assis le pilote à la bonne place dans la maquette, branché quatre aiguilles et vu *ton* planeur dans FlightGear. N’essaie pas de tout faire en une fois : chaque fiche a un point d’arrêt. Tu peux fermer l’ordinateur à cet endroit et reprendre demain.

**Avant de commencer.** Sur Windows, prépare Python 3.11 ou 3.13, FlightGear avec ses données et, pour la dernière séance seulement, FFmpeg. Les [instructions d’installation avec les liens](../atelier.md#1-prépare-ton-établi) restent disponibles. Les blocs gris se copient sans les trois accents graves. Le texte après un `#` en Python est une note pour toi. Respecte les espaces au début des lignes. Un point dans le code veut dire une virgule dans un nombre : écris `0.50`, pas `0,50`.

| Séance | Ce que tu fais toi-même | À mettre sur ta table avant de continuer |
|---|---|---|
| [1. Mesurer](01-mesures.md) | Choisir la bonne vue, lire une dimension, convertir, pointer deux pixels et garder la trace | Une fiche de mesure par cote, avec sa limite |
| [2. Construire la coque et les pièces](02-maillage.md) | Écrire une recette Python qui relie des points ; produire **src/SW233/Models/sw233.ac** | Deux demi-ailes de 7,7724 m et une ficelle séparée du tube |
| [3. Donner du poids et de la portance](03-vol.md) | Écrire les instructions qui produisent **src/SW233/sw233.xml** | Six forces ou moments ; aucune hélice |
| [4. Brancher la maquette](04-configuration.md) | Écrire **src/SW233/sw233-set.xml** et **src/SW233/Models/sw233-model.xml** | Un siège avant, douze animations et une conversion vérifiée au crayon |
| [5. Faire les listes](05-listes.md) | Écrire **src/SW233/Checklists/sw233.xml** | Quatre listes que tu peux ouvrir, sans commande de vol automatique |
| [6. Peindre](06-peinture.md) | Écrire **tools/panel.py**, poser les vis et coller l’image sur la planche | Une copie peinte ; les aiguilles bougent encore |
| [7. Essayer, filmer, partager](07-essais.md) | Assembler le paquet, charger CYJN, lire la télémétrie et refaire le film | Un vol que quelqu’un d’autre peut refaire |
| [8. Examiner le centrage](08-centrage.md) | Calculer les moments, vérifier les masses dans FlightGear, expliquer la réserve de profondeur | Calcul manuel, captures et résultats, y compris les échecs du solveur |
| [9. Comprendre les repères](09-reperes.md) | Séparer datum, dessin et référence des moments ; tester une translation | Un schéma, une capture native et quatre expériences comparables |
| [10. Animer la profondeur](10-profondeur.md) | Lire les 23°, découper la gouverne et vérifier les butées dans FlightGear | Captures natives et équilibre avant/après |
| [11. Régler les occupants](11-occupants.md) | Relier une fenêtre aux masses et lire le CG effectif | Calcul indépendant, captures solo/biplace et restauration |
| [12. Installer et lancer](12-installation.md) | Fabriquer un paquet contrôlé, le déplacer et lancer la bonne copie | Chemins avec espaces, manifeste et captures natives |
| [13. Présenter le planeur](13-selecteur.md) | Préparer les métadonnées, la capture et la miniature | Fiche et aperçu vérifiés dans le lanceur |
| [14. Fermer le cockpit](14-enveloppe.md) | Réparer les flancs et vérifier les raccords | Comparaisons natives, mesures et limites |
| [15. Délimiter les panneaux](15-panneaux.md) | Incliner le pare-brise et identifier les vitrages et contours fixes | Captures comparées et atlas actualisé |
| [16. Comparer les proportions](16-proportions.md) | Mesurer des rapports et distinguer écart au dessin et erreur réelle | Figure, tableau de décisions et protocole de relevé |
| [17. Vérifier les références](17-references.md) | Identifier la variante, séparer cote et station de masse, préparer un relevé | Registre sourcé, schéma original et formulaire |
| [18. Préparer les relevés](18-releves.md) | Produire les vues et limites de dix pièces, préparer la comparaison avec un vrai appareil | Dossier reproductible ; mesures réelles encore attendues |

[Atlas illustré des pièces](atlas-pieces.md). Les nombres d’animations et de pièces cités dans les premières séances sont des repères historiques.

**Ouvre ton établi.** Crée dans Documents un dossier *Mon-Schweizer* vide. Ouvre-le dans l’Explorateur ; dans sa barre d’adresse, écris `powershell` puis Entrée. Toutes les commandes de ce livre partent de là. Colle ces lignes une par une :

```powershell
New-Item -ItemType Directory src/SW233/Models, src/SW233/Checklists, tools, notes
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy==2.3.5 Pillow==12.0.0 jsbsim==1.2.3
```

Pour créer un fichier indiqué sur une fiche, ouvre le Bloc-notes, colle le premier bloc, puis **Fichier → Enregistrer sous**. Choisis **Tous les fichiers** et **UTF-8**, puis le nom exact. Active l’affichage des extensions dans l’Explorateur : *fabrique.py.txt* n’est pas *fabrique.py*. Lorsqu’une fiche dit « ajoute », va **tout en bas du même fichier** avant de coller le bloc suivant. Une ligne vide entre deux blocs convient. N’ajoute pas les phrases du livre dans le fichier.

**D’où vient cet ordre ?** Au début du projet, le dépôt et la licence ont précédé l’avion ; une silhouette et le calcul du vol ont précédé les instruments. Les tests ont d’abord produit un rejeu dessiné. Les manuels et les photos ont ensuite guidé la seconde forme, puis le Pitot et la ficelle. Le premier vol dans FlightGear a révélé un siège invisible et une coque qui cachait les commandes. C’est pourquoi tu fabriqueras directement la forme corrigée. Ensuite sont venus le décor de CYJN, les deux angles de caméra, le grain du tableau et le lecteur web. La GPL-3.0-only s’applique à la version que tu reconstruis ; les anciennes versions MIT conservent leur notice. Les [commits](https://github.com/steveprudhomme/sw233-flightgear/commits/main/) permettent de revoir les versions, mais tu n’as pas besoin de Git pour apprendre.

**Ce que “depuis zéro” veut dire ici.** Tu écris les fichiers de l’aéronef avec les blocs du livre, sans les prendre dans un avion déjà construit. FlightGear, JSBSim et Python sont les outils installés. Pour rejouer exactement notre film, la dernière séance réemploie les outils de tournage du projet et explique chacun. Aucune étape ne demande une IA.


## Nouveaux ateliers de réalisme

- [19. Verre et reflets](19-realisme.md) : séparer le verre, comparer dans FlightGear et vérifier les commandes.
- [20. Livrée provisoire C-FYLP](20-livree.md) : peindre une surface, lire les lettres des deux côtés, reconnaître les références manquantes.
- [21. Deux occupants](21-equipage.md) : construire les corps et les tenues, afficher selon les masses, corriger les raccords.

- [22. Vérifier dans FlightGear](22-verifications-visuelles.md) : préparer une séance isolée, contrôler les surfaces et filmer une présentation honnête.

- [23. Relever les formes avant](23-releves-avant.md) : repères photographiques, incertitude, inventaire fixe/mobile et comparaison native avant reconstruction.

- [24. Reconstruire les courbes avant](24-formes-avant.md) : nez, coque, vitrage, lissage et comparaisons natives, avec chaque pièce illustrée.

- [25. Finir les formes et cadres](25-finitions-avant.md) : comparaison photo/modèle, capot, raccord arrière, joints, fixations et raccord du mât ; essais natifs et limites.

- [26. Ouvrir la verrière](26-ouverture-verriere.md) : commande au sol, poignée, vitrage arrière fixe et preuves dans FlightGear.

- [27. Observer les raccords et la place arrière](27-raccords-arriere.md) : vitrage ajusté, panneaux gris, dossier moulé et passage de sangle.

- [28. Comparer la silhouette de la verrière](28-silhouette-verriere.md) : correction en cours, profil, ouverture et place arrière.

- [29. Vérifier les dimensions et le dos du fuselage](29-dimensions-et-fuselage.md) : cotes du manuel, corrections et comparaison native.

- [30. Placer les roues avec les repères du manuel](30-reperes-et-train.md) : stations, distances, hauteur et limites de l’assiette.

- [31. Faire toucher le dessin au sol](31-contacts-sol.md) : contacts, pose, roulage et limites de la suspension.

- [32. Garder le pneu au-dessus du sol](32-pneu-au-sol.md) : compression, inclinaison et gros plans natifs.

- [33. Faire suivre la pente au pneu](33-pneu-pentes.md) : sondes du terrain, banc incliné et limites.

- [34. Observer le pneu pendant un déplacement sur pente](34-roulage-pentes.md) : relevés image par image et fermeture des séances de test.

- [35. Reconnaître les roues sous les ailes](35-roues-aile.md) : ressorts, vues natives et contacts recalés, avec les limites des pneus rigides.

## Règles des prochains ateliers

Les nouveaux ateliers suivent le [guide de rédaction accessible](../guide-redaction.md).
Chaque tâche présente son but, ses actions, ses images et son résultat attendu.

- [36. Comparer le profil au manuel A12](36-comparaison-a12.md) : superposition, repères des pilotes et limites du calage.

- [37. Corriger le nez et le patin](37-nez-patin.md) : semelle courbe, contacts et limites du relevé.

- [38. Raccorder l’aile au dos du fuselage](38-profil-arriere.md) : profil A12 et limites des angles estimés.

- [39. Reprendre le nez et la verrière](39-nez-verriere.md).

- [40. Affiner les zones annotées](40-retouches-profil.md).

- [41. Séparer le gouvernail de direction](41-gouvernail.md).

- [42. Comparer le dessus et la face](42-vues-a1.md).

- [43. Arrondir l’empennage horizontal](43-empennage-arrondi.md).

- [44. Vérifier les aérofreins sur J1](44-aerofreins.md).

- [45. Ouvrir les quatre aérofreins](45-quatre-aerofreins.md).

- [46. Retrouver le contour d’aile coté](46-contour-ailes.md).

- [47 — Mesurer les angles des ailes](47-angles-ailes.md)

- [48 — Ajouter le vrillage des ailes](48-vrillage.md)

- [49 — Garder les gouvernes bleues](49-profondeur-bleue.md)

- [50 — Mesurer les repères A1](50-reperes-contours.md)
- [51 — Replacer l’empennage horizontal](51-position-empennage.md)

- [52 — Affiner le nez et raccorder la verrière](52-largeur-nez.md)

- [53 — Dégager les aérofreins](53-peau-aerofreins.md)

- [54 — Relever les ailerons avant leur découpe](54-releves-ailerons.md)

- [55 — Construire les ailerons mobiles](55-ailerons-mobiles.md)

[56 — Relevés de verrière et cinq positions](56-releves-verriere.md).

- [57 — Localiser les contacts du cadre](57-contacts-verriere.md)
- [58 — Dégager le cadre mobile](58-degagement-cadre.md)

- [59 — Incliner le bord avant de la verrière](59-bord-avant-verriere.md)

- [60 — Relever la porte arrière](60-releves-porte.md)

- [61 — Corriger le contour de porte](61-contour-porte.md)

- [62 — Séparer la peau de porte](62-peau-porte.md)

- [63 — Ouvrir la porte arrière au sol](63-ouverture-porte.md)

- [64 — Situer le dossier et le passager arrière](64-dossier-passager.md)

- [65 — Identifier le panneau derrière la tête](65-protection-tete.md)

- [66 — Corriger les faces de la demi-lune](66-faces-demi-lune.md)

- [67 — Examiner le panneau gris sous plusieurs lumières](67-eclairage-panneau.md)

- [68 — Arrondir le moulage derrière la tête](68-moulage-panneau.md)

- [69 — Contrôler l’ouverture après le moulage](69-ouverture-alpha26.md)

- [70 — Reprendre le cadrage cockpit](70-cadrage-cockpit.md)

- [71 — Vérifier le contour du panneau gris](71-contour-panneau.md)

- [72 — Rendre les harnais portés visibles](72-harnais-portes.md)

- [73 — Identifier les deux commandes de largage](73-commandes-largage.md)

- [74 — Vérifier le largage fonctionnel](74-largage-fonctionnel.md)

- [75 — Vérifier le câble natif](75-cable-natif.md)

- [76 — Vérifier le raccord sous le nez](76-alignement-cable.md)

- [77 — Relier le câble au crochet](77-crochet-nez.md)

- [78 — Vérifier les limites du largage](78-limites-largage.md)

- [79 — Refuser les captures vides](79-captures-valides.md)

- [80 — Protéger les anciens outils de capture](80-captures-anciennes.md)

- [81 — Vérifier les 22 autres outils dans FlightGear](81-outils-natifs.md)

- [82 — Cadrer le poste arrière et les spoilers](82-cadrages-demo.md)

- [83 — Diagnostiquer les captures de 1 × 1 pixel](83-diagnostic-captures.md)

- [84 — Prévenir les captures de fenêtres réduites](84-fenetre-capture.md)

- [85 — Contrôler chaque capture ancienne](85-captures-repetees.md)

- [86 — Vérifier les autres scénarios par capture](86-scenarios-par-capture.md)

- [87 — Protéger une capture sans lanceur](87-captures-autonomes.md)

- [88 — Vérifier les 30 commandes autonomes](88-matrice-autonome.md)

- [89 — Cadrer les deux roues d’aile](89-cadrage-roues-aile.md)
