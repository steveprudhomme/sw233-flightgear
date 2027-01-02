# Feuille de route — Schweizer SGS 2-33

Revue : **1 janvier 2027**. Les lots définissent du contenu, pas des dates promises. / Reviewed: **1 January 2027**. Stages define scope, not promised dates.

## Vision et périmètre

Reproduire dans FlightGear un Schweizer SGS 2-33 crédible aux couleurs des Cadets de l’aviation royale du Canada, avec une construction expliquée pas à pas. Les détails attestés, les choix artistiques et les essais doivent rester identifiables.

Prototype de simulation sous GPL-3.0-only, non certifié pour l’instruction réelle. Les ressources tierces gardent leurs droits ; aucune fidélité exacte de géométrie, d’uniforme ou de performances n’est annoncée sans référence.

## État actuel / Current status

**Public :** mainteneur et personnes qui suivent le projet. **But :** trouver le prochain travail et sa preuve de fin.
**Audience:** maintainer and project followers. **Goal:** find the next task and its completion evidence.

**Version publiée / Published version:** [0.1.0-alpha.33](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.33).
PR #40 fusionnée après quatre contrôles réussis. / PR #40 merged after four successful checks.

| Domaine / Area | Réalisé / Completed | Reste à vérifier / Still to verify |
|---|---|---|
| Formes / Shapes | Reprises nez, coque, ailes et empennages avec superpositions / Nose, shell, wing and tail revisions with overlays | Fidélité globale, dessous constructeur, cotes inconnues / Overall fidelity, manufacturer underside view, unknown dimensions |
| Cockpit | Moulage accepté ; coussins, harnais portés, verrière et porte mobiles / Accepted moulding; cushions, worn harnesses, moving canopy and door | Dimensions du moulage, harnais au repos, mécanismes réels / Moulding dimensions, resting harnesses, real mechanisms |
| Largage / Release | Deux commandes fonctionnelles, crochet simplifié et câble aligné / Two working controls, simplified hook and aligned cable | Touche physique o, mécanisme détaillé, lancement en vol / Physical o key, detailed mechanism, airborne launch |
| Validation | 218 tests ; 24 scénarios natifs exécutés (VIS-81.14) / 218 tests; 24 native scenarios executed (VIS-81.14) | Performances réelles, Linux et parcours débutant / Real performance, Linux and beginner workflow |
| Documentation | 70 paires FR/EN ; chaîne DITA quatre formats / 70 FR/EN pairs; four-format DITA pipeline | Traduction intégrale, extension du manuel et accessibilité / Full translation, manual expansion and accessibility |
| Livrée / Livery | Jaune/bleu C-FYLP provisoire / Provisional yellow/blue C-FYLP | Références propres à chaque appareil / Aircraft-specific references |

Une case cochée confirme son travail précis, pas toutes les dimensions ni la fidélité globale.
A checked box confirms its specific task, not every dimension or overall fidelity.
Les objectifs parents restent ouverts si une partie du critère manque. Les résultats datés plus bas décrivent leur version historique.
Parent goals stay open when part of their criterion is missing. Dated results below describe their historical version.

## Prochaines étapes, dans l’ordre / Next steps, in order

Responsable de chaque lot : mainteneur ; validation visuelle avec l’utilisateur. Les intervenants externes restent à confirmer.
Owner of each stage: maintainer; visual review with the user. External reviewers remain to be confirmed.

| Ordre / Order | Objectif et étapes / Goal and steps | Livrable et critère de fin / Deliverable and completion criterion |
|---|---|---|
| Préalable — VIS-81.12 | Prévenir les captures de fenêtres réduites sans reprise silencieuse / Prevent minimized-window captures without silent retries | Relever l’état réel de la fenêtre ; conserver tout refus / Record actual window state; retain every rejection |
| 1 — VIS-81.6, EXT-47e | Identifier variante et cotes du crochet ; vérifier la touche o ; préparer les scénarios de traction / Identify hook variant and dimensions; check the o key; prepare towing scenarios | Fiche de référence et rapport natif ; distinguer treuil au sol, remorquage en vol et estimations / Reference sheet and native report; distinguish ground winch, airborne tow and estimates |
| 2 — VIS-05, VIS-66 | Poursuivre les comparaisons image sur image ; cibler dessous, accessoires et détails encore non confirmés / Continue image overlays; target underside, accessories and unconfirmed details | Une fiche et des vues FlightGear par pièce ; validation visuelle explicite / One record and FlightGear views per part; explicit visual acceptance |
| 3 — VIS-50, EXT-47, VIS-80.2 | Identifier tableau et ouvertures d’aile ; compléter accessoires et harnais selon les références / Identify placard and wing openings; complete accessories and harnesses from references | Pièces sourcées, dimensions ou estimations indiquées, images bilingues / Sourced parts, labelled dimensions or estimates, bilingual images |
| 4 — DOC-60/61, I18N-01 | Étendre DITA et les traductions ; vérifier parcours et accessibilité / Expand DITA and translations; verify workflows and accessibility | Quatre formats FR/EN vérifiés ; essai débutant consigné / Four verified FR/EN formats; recorded beginner trial |
| 5 — PED-01 | Retrouver le programme pratique des camps, puis préparer une leçon pilote / Locate the camp practical syllabus, then prepare a pilot lesson | Scénario bilingue sourcé, revue qualifiée, sous-titres et transcription / Sourced bilingual script, qualified review, captions and transcript |

Le modèle reste prioritaire. La documentation bilingue accompagne chaque correction ; sa révision globale suit en deuxième priorité.
The model remains the priority. Bilingual documentation accompanies each correction; its full review is the second priority.

## Comparaison SGS 2-33 et essais préalables / SGS 2-33 comparison and baseline tests

Ce lot précède tout réglage du modèle de vol ou des instruments. / Complete this stage before tuning the flight model or instruments.

Critères et cibles / Criteria and targets: [cahier des charges français](docs/cahier-des-charges.md) · [English requirements](docs/en/cahier-des-charges.md).

- [x] Comparaison documentaire des familles FS98, Piper, GrandSkies, FlightGear et X-Plane consignée ; niveau de preuve indiqué par version. / Recorded comparison of the FS98, Piper, GrandSkies, FlightGear and X-Plane families, with evidence limits by version.

- [ ] REF-233 — Identifier variante, numéro de série, révision des manuels et équipement du planeur cible. / Identify the target variant, serial number, manual revisions and installed equipment.
- [ ] FDM-233 — Mesurer le centrage, les débattements et la polaire du modèle actuel. / Measure the current model’s centre of gravity, control travel and glide polar.
- [ ] INS-233 — Essayer les cadrans sur banc puis en vol simulé. / Test the gauges on the bench and in simulated flight.
- [ ] REV-233 — Archiver les mesures, les écarts et les limites avant de choisir une correction. / Archive measurements, discrepancies and limitations before selecting a correction.

## Guide appliqué et preuves / Applied guide and evidence

Le [bilan DOC-82](docs/planification/revue-roadmap-2027-01-01.md) explique les changements de cases et les réserves.
The [DOC-82 review](docs/en/planification/revue-roadmap-2027-01-01.md) explains checkbox changes and remaining limits.
Il applique le guide de projet consulté sur Google Drive : responsable, objectif, livrable, étapes et résultat vérifiable.
It applies the project guide read on Google Drive: owner, goal, deliverable, steps and checkable result.
Les essais de simulation, la revue visuelle et les mesures constructeur restent distincts.
Simulation checks, visual review and manufacturer measurements remain separate.

## Détail des objectifs et historique / Detailed goals and history

Les identifiants et les liens existants sont conservés. Les anciennes mentions « en attente » décrivent leur lot, pas l’état actuel.
Existing identifiers and links are retained. Old “pending” statements describe their stage, not the current state.
L’[archive du 17 novembre](docs/planification/archive-roadmap-2026-11-17.md) conserve les protocoles antérieurs.
The [17 November archive](docs/planification/archive-roadmap-2026-11-17.md) preserves earlier protocols.

## VIS-05 — Objectifs de fidélité visuelle / Visual fidelity goals

**Statut global : en cours.** Le rejet du lot40 appartient à l’historique. Les corrections ultérieures et leurs acceptations sont suivies par sous-lot. / **Overall status: in progress.** Stage40 rejection is historical. Later corrections and acceptance are tracked by substage. Les dix nouvelles références sont conservées localement et analysées dans le [dossier extérieur lot01](docs/references/analyse-exterieur-lot-01.md), avec [manifeste des originaux](docs/references/exterieur-lot-01.json).

Responsable : mainteneur, avec revue visuelle utilisateur. Ordre : références et comparaison → nez/coque/verrière → ailes et queue → équipements → livrée/matériaux → intégration. Pas de date ferme. Chaque lot doit comporter un plan commité avant modification, un tutoriel illustré et des preuves FlightGear.

| Étape | Sous-étapes et références | Critère de fin |
|---|---|---|
| [x] **VIS-05a — vues de référence** | Classer photos/illustrations, séparer appareils/époques ; identifier les inscriptions ; relever contours et rapports de dimensions, noter perspective et inconnues ; préparer vues natives comparables au lot40 | Fiche de relevé traçable pour chaque pièce, six vues générales et gros plans avant ; aucune cote en mètres inventée |
| [ ] **VIS-05b — nez et coque** | Reconstruire les courbes avant, sections, flancs et ventre ; conserver les arêtes structurelles observées ; corriger raccords de porte et dessous (EXT-02/03/05) | Silhouettes avant/profil/oblique comparées ; courbes continues dans les zones rondes, arêtes conservées où attestées ; aucun trou ni superposition |
| [ ] **VIS-05c — verrière et porte** | Bombé du pare-brise, sections latérales, raccord sous aile, cadres/joints, charnières/poignées et limites de porte (EXT-02/03/05) | Comparaison intérieur/extérieur ; coque et verrière raccordées ; pas d’occultation des instruments ou de traversée des personnages |
| [ ] **VIS-05d — ailes et haubans** | Bord d’attaque, épaisseur visuelle documentée, emplanture, effilement, saumons, section des haubans et attaches (EXT-01/03/04/09/10) | Comparaisons dessus/dessous/face ; profils estimés signalés ; aucune prétention de recalibrage du FDM |
| [ ] **VIS-05e — gouvernes et spoilers** | Délimiter ailerons, profondeur, direction ; ajouter jeux/charnières ; revoir volumes et logements des spoilers avec références complémentaires | Débattements vérifiés dans FlightGear, vues cockpit et extérieures ; axes préservés, pas d’interpénétration ni peau désolidarisée |
| [ ] **VIS-05f — empennages** | Revoir contours arrondis, épaisseur, raccords, attaches et parties mobiles (EXT-01/04/10, photos complémentaires à obtenir) | Silhouettes de queue comparées dans trois vues ; inconnues de dimensions conservées |
| [ ] **VIS-05g — train et accessoires** | Pneu/jante, patin/supports, roulette arrière et roulettes d’ailes ; crochets, mât avant, Pitot et ficelle, poignées et fixations (EXT-02/03/04/05/09) | Inventaire pièce par pièce illustré, fonctions confirmées ; positions et dégagements comparés, aucune cote déduite sans échelle |
| [ ] **VIS-05h — livrée par appareil** | Corriger tracé bleu/éclair, cadres, inscriptions bilingues, emblème, drapeau/numéro, bandes et lettres d’ailes ; établir variantes identifiées ; conserver C-FYLP provisoire tant que sa couverture manque | Carte de placement par surface avec source ; textes dans le bon sens ; aucune combinaison C-GCLX/MANITOBA/C-FYLP non attestée |
| [ ] **VIS-05i — matériaux et détails** | Peinture, métal, revêtement, vitrage, caoutchouc ; reliefs de construction et usure mesurée ; reflets équilibrés, UV et densité de texture homogènes | Captures sous deux éclairages ; détails à l’échelle, instruments lisibles ; provenance des textures et compromis documentés |
| [ ] **VIS-05j — lissage et anticrénelage** | Séparer silhouette, normales et marches de pixels ; vérifier réglages réellement disponibles dans FlightGear ; comparer rendu identique à résolution fixe, puis mouvement ; mesurer coût | Avant/après géométrie et anticrénelage séparés ; arêtes voulues préservées, pas de scintillement observé dans le parcours testé ; limites de cadence explicites |
| [ ] **VIS-05k — cockpit et occupants** | Revoir volumes vus à travers la nouvelle verrière, sièges, tableau, posture, mains, formes du visage et plis des tenues ; compléter références intérieures | Captures avant/arrière/extérieures ; pas de traversées, noms lisibles ; personnages et badges artistiques identifiés |
| [ ] **VIS-05l — validation et tutoriel** | Pour chaque pièce : image de référence locale, relevé expliqué dès 10 ans, recette exacte, planche de pièce et capture native avant/après ; vérifier LOD, animations, performances et paquet ; mettre à jour aperçu, vidéo, MD et GitHub | Tests et reconstruction réussis **et** revue de ressemblance avec l’utilisateur ; résultat visuel accepté explicitement avant clôture |

### VIS-05a — séance de relevés avant toute reconstruction

Plan préalable `5e717b9`. [Preuves publiées : releves-41](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/releves-41), 13 fichiers vérifiés par SHA-256.

- [x] **A41-01** Choisir EXT-02 comme profil oblique de travail, EXT-03 pour le bombé et DET-03/05 pour la séparation mobile ; garder identités et limites photographiques.
- [x] **A41-02** Enregistrer points et contours en pixels sur les originaux, incertitude de pointage et rapports sans unité ; produire une fiche reproductible nez/coque/verrière sans conversion arbitraire en mètres.
- [x] **A41-03** Extraire les limites des pièces du modèle actuel et identifier fixe/mobile/candidat à découper ; ne pas fixer la charnière sans preuve.
- [x] **A41-04** Capturer six vues générales et des gros plans natifs dans une séance FlightGear isolée ; enregistrer caméra, éclairage et version, comparer qualitativement aux références sans prétendre à une calibration photogrammétrique.
- [x] **A41-05** Écrire un atelier pour débutant avec images, calculs simples, écarts observés et données manquantes ; vérifier liens, rapports et intégrité des originaux.
- [x] **A41-06** Publier les relevés, captures et documentation ; actualiser MD et GitHub. Aucun changement de forme ni du FDM dans cette séance.

### Lot42 — reconstruction VIS-05b/c

- [x] **BC42-01** Reconstruire la recette de base ; inventorier coutures coque/vitrage, matériaux, objets animés, UV et dégagements occupants. Conserver les valeurs estimées comme telles.
- [x] **BC42-02** Ajouter des sections longitudinales courbes au nez et à la coque avant ; affiner les sections transversales sans effacer les cassures réelles du ventre. Vérifier fermeture, symétrie et absence de faces dégénérées.
- [x] **BC42-03** Refaire le bombé du pare-brise, les sections de verrière et les cadres ; partager exactement les bords avec la coque. Maintenir le raccord sous aile et les instruments dégagés ; ouverture au sol distincte de ce lot de forme.
- [x] **BC42-04** Adapter les dépendances strictement nécessaires : peau UV, attaches éventuelles, tests de couverture et dégagements ; garder les gouvernes et le FDM inchangés. Vérifier la reconstruction exacte du tutoriel.
- [x] **BC42-05** Comparer mêmes caméras/éclairage au lot41 dans FlightGear, intérieur/extérieur et grille UV ; produire images avant/après et planches des pièces reprises, corriger les défauts observés.
- [x] **BC42-06** Documenter chaque choix de forme et hypothèse dès 10 ans, actualiser aperçu/description si pertinent, publier sources, paquet et preuves sur GitHub. La ressemblance finale reste soumise à revue utilisateur.

**Livraison technique lot42 :** [formes-42](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/formes-42), source `6e0822f`, 25 fichiers publiés et empreintes vérifiées. La revue de ressemblance et les détails restant dans VIS-05b/c ne sont pas clos par cette livraison.


### Lot44 — ouvrir la verrière au sol

Priorité confirmée avant VIS-05d. Préversion visée : `0.1.0-alpha.2`.

- [x] **C44-01** Comparer DET-01/03/05/09 et le manuel ; identifier la verrière avant mobile, les vitrages arrière fixes, le côté des charnières et le verrou. Consigner les dimensions et la course estimées.
- [x] **C44-02a** Appliquer la précision du 17 novembre : occupant arrière sous l’aile, vitrage fixe central entre les ailes. Retirer le recouvrement des ailes sur ce vitrage ; vérifier dessus et place arrière.
- [x] **C44-02** Séparer vitrage, cadres, joints et fixations mobiles ; placer les charnières et la poignée du bon côté. Conserver le raccord sous aile et la porte arrière fixes.
- [x] **C44-03** Ajouter un état commun : fermé verrouillé, en mouvement, ouvert ; commande par poignée et menu FR/EN. Refuser l'ouverture en vol ou en déplacement. Permettre la fermeture, gérer pause et réinitialisation, sans effet aérodynamique inventé.
- [x] **C44-04** Afficher l'état réel dans les checklists FR/EN ; conserver les acronymes et distinguer la porte arrière fixe.
- [ ] **C44-05** Tester refus, commande répétée, fermeture, pause, réinitialisation et changement de langue dans FlightGear ; capturer 0/25/50/75/100 % depuis le cockpit et l'extérieur, avec et sans occupants.
- [x] **C44-06** Examiner les dégagements avec le nez, les ailes, le tableau et les personnages ; vérifier les pièces mobiles et la recette complète du tutoriel.
- [x] **C44-07** Publier le tutoriel illustré selon le guide de rédaction, les limites, le paquet SemVer, les MD et les preuves sur GitHub. L'essai par un enfant et l'acceptation de ressemblance restent distincts.

### Lot43 — finition des formes VIS-05b/c

Objectif : corriger les écarts visibles du lot42 avant de passer aux ailes. La clôture
technique de ce lot ne vaut pas acceptation utilisateur de la ressemblance ;
l'ouverture animée reste dans VIS-05c.1 à c.3.

- [x] **BC43-01** Revoir EXT-02/03/05 et DET-03/05 ; confronter nez, hauteur des flancs, cadre avant et raccord sous aile au lot42 ; consigner observations, estimations et inconnues.
- [x] **BC43-02** Corriger le volume du nez et son raccord aux flancs ; adoucir la pointe sans supprimer les cassures du ventre ; adapter les attaches avant uniquement si le nouveau capot l'exige.
- [x] **BC43-03** Corriger le raccord haut arrière et les vitrages latéraux ; détailler cadres, joints, contours et fixations visibles avec dimensions estimées explicites ; conserver tableau, occupants et enveloppe fermée.
- [x] **BC43-04** Comparer aux photos dans une galerie locale et dans FlightGear : profil, face, obliques, cockpit, deux orientations d'éclairage et grille UV ; examiner chaque pièce et corriger les écarts constatés.
- [x] **BC43-05** Vérifier coutures, surfaces, symétrie, UV, dégagements et animations affectées ; reconstruire exactement depuis le tutoriel ; conserver le FDM inchangé.
- [x] **BC43-07** Adopter SemVer : première préversion `0.1.0-alpha.1`, fichier VERSION unique, concordance avec FlightGear et le manifeste ; documenter la compatibilité et conserver les anciennes publications.
- [x] **BC43-08** Tester cette concordance, publier sous `v0.1.0-alpha.1` et vérifier les fichiers GitHub.
- [x] **BC43-06** Illustrer la démarche dès 10 ans avec les pièces et captures avant/après ; actualiser MD, aperçu, paquet et GitHub ; distinguer finition réalisée, mécanisme restant et revue utilisateur.

**État après finition :** formes statiques du nez, des flancs et de la verrière reprises,
cadres/joints/fixations et poignée de représentation ajoutés ([atelier25](docs/construction/25-finitions-avant.md)).
Les cases globales VIS-05b/c restent ouvertes pour la revue de ressemblance et les
charnières non confirmées ; elles ne signifient pas que le lot technique est à refaire.
**Lot44 : ouverture avant réalisée et vérifiée, avec réserves explicites.**
Voir [le tutoriel26](docs/construction/26-ouverture-verriere.md) et [le bilan](docs/validation/verriere-lot44.md).
Le vitrage arrière est fixe entre les ailes ; le passager arrière reste sous l’aile.
La course réelle et l’acceptation de ressemblance restent attendues.
La réinitialisation complète ferme FlightGear sur cette machine, y compris avec alpha.1.
La reprise des ailes ne clôt pas ces réserves.

### Complément lot02 — détails et ouverture au sol

[Analyse détaillée](docs/references/analyse-details-lot-02.md) · [Manifeste des onze fichiers](docs/references/details-lot-02.json). Six images nouvelles, quatre reprises du lot01 et une copie du presse-papiers, vérifiées par empreintes. Les originaux sont conservés localement. Ces sous-tâches précisent les étapes ci-dessus, sans les déclarer réalisées.

- [ ] **VIS-05c.1 — mécanisme réel :** identifier ensembles fixe/mobile, côté et axe de charnière, poignée, verrou et butée ; comparer ouvert/fermé ; faire confirmer la course, sans angle arbitraire présenté comme mesuré.
- [x] **VIS-05c.2 — ouverture au sol :** commande de menu FR/EN et poignée cliquable reliées au même état ; animation progressive, fermeture/verrouillage, ouverture autorisée au sol immobilisé ; définir détection sol/vitesse, pause et réinitialisation. Menu et poignée livrés ; aucun nouveau raccourci. Réinitialisation complète limitée par FG-44-01.
- [ ] **VIS-05c.3 — recette d'ouverture :** captures 0/25/50/75/100 %, intérieur/extérieur, occupants présents/absents ; absence de collision avec aile/nez/tableau ; refus en vol, commande répétée et cohérence de la checklist. Aucun largage de verrière ou effet aérodynamique inventé.
- [ ] **VIS-05k.1 — panneau arrière gris :** panneau principal, relief supérieur, raccord sous aile, ouverture de sangle, vis, plaque et habillages latéraux ; comparer cockpit vide/occupé (DET-02/06).
- [x] **VIS-05k.2 — coussins bleus :** volumes séparés, épaisseur, coins adoucis et texture textile ; sièges toujours présents sans personnages ; mesures réelles ou estimations explicitement identifiées.
- [ ] **VIS-05k.3 — harnais olive :** cheminement, largeur/épaisseur, boucles et retours, ancrages à confirmer ; états porté/reposant sur siège, pas de traversée du corps ; ne pas inventer de point d'ancrage caché (DET-01/02/05/06).
- [ ] **VIS-05g.1 — mât/Pitot/ficelle :** embase, branches coudées, diamètre, espacement, extrémités et attaches ; confirmer fonctions par référence technique ; relevés en pixels puis échelle documentée, conserver animation et visibilité de ficelle.
- [ ] **VIS-05g.2 — largage arrière :** identifier boule, support et course par schéma et gros plan concordants ; prévoir action commune avec largage avant ; ne pas attribuer cette fonction à l'objet rouge/blanc masqué de DET-06 sans confirmation.
- [ ] **VIS-05g.3 — patin courbe :** profil remontant, semelle, largeur/épaisseur, supports et intervalle sous coque ; captures profil/dessous ; validation des contacts FDM séparée (DET-08).
- [ ] **VIS-05f.1 — détail de queue :** partie fixe jaune, direction bleue, charnières, commandes, raccords et roulette ; confirmer couleur et surfaces de profondeur sur vues complémentaires (DET-04).
- [ ] **VIS-05h.1 — marquages précis :** drapeau canadien sur la pièce correcte, emblème avant, chiffre de nez, éclair bleu et textes ; relevés par variante, contours éditables et aucune lettre en miroir (DET-03/04/05/08/10).
- [ ] **VIS-05l.1 — preuve par détail :** fiche de chaque pièce avec ID photo, observation/estimation/inconnue, dimensions traçables, explication dès 10 ans, vue native avant/après et essai de la commande si interactive ; revue utilisateur avant clôture.

**VIS-05a : relevé préparatoire réalisé** ([atelier23](docs/construction/23-releves-avant.md)) : sept points avec incertitude, onze objets inventoriés, neuf captures natives. Les cotes réelles et la cinématique de charnière restent à confirmer. **Lot42 : première reconstruction VIS-05b/c réalisée**, [atelier24](docs/construction/24-formes-avant.md). Neuf objets repris, contrôle natif et recette vérifiée ; revue de ressemblance, quincaillerie et ouverture restent ouvertes. Les autres lignes restent planifiées. Les nouvelles images enrichissent L40-R mais n’établissent pas encore la livrée actuelle exacte de C-FYLP ; L40-R/R2 et les références d’insignes restent ouverts.

## Lots techniques précédents : base fonctionnelle du réalisme

### VIS-01u — matériaux du tableau (terminé : premier réglage)

Preuves : [tutoriel illustré, section Q](docs/construction/06-peinture.md#q--donner-une-matière-différente-à-la-peinture-du-tableau).

Responsable : mainteneur. Référence de disposition : photo C-FYLP ; valeurs optiques artistiques.

- [x] Inventorier les matériaux et distinguer peinture, caoutchouc, métal, verre et surfaces d’instruments.
- [x] Capturer l’état initial dans FlightGear avec cadrage fixe et deux orientations d’éclairage.
- [x] Séparer la peinture mate des matériaux des cadrans ; réduire son aspect auto-éclairé sans changer les aiguilles, textes, géométrie ou commandes.
- [x] Comparer avant/après ; vérifier la lecture des instruments, cartes et radio.
- [x] Synchroniser la recette, expliquer les réglages au débutant avec images, vérifier reconstruction et paquet.
- [x] Publier les preuves et actualiser les MD et GitHub.

**Critère :** peinture visuellement distincte des instruments sous deux éclairages ; aucune variation des indications ou des sources aérodynamiques. Ce premier lot n’est pas une promesse de cockpit déjà photoréaliste.

### Incrément 40 — compléments techniques VIS-01v/w à VIS-04b

Plan autorisé et commité avant l’implémentation (`91daadc`).
Lot technique publié : **45 fichiers vérifiés par SHA-256**, contrôles GitHub Python 3.11/3.13 et site réussis.
Preuves : [atelier 22](docs/construction/22-verifications-visuelles.md), [publication visuals-40](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/visuals-40).
Chaque ligne correspond à un résultat vérifiable. Les réalisations du lot 39 sont
séparées des compléments ; les références absentes ne sont pas des travaux terminés.

Répartition : agent vitrages (banc et protocole), agent livrée (références, UV et
surfaces), agent équipage (références, posture et niveaux de détail). Le mainteneur
intègre, vérifie dans FlightGear, complète les captures, contrôle les recettes et publie.

### VIS-01v/w — verre de la verrière et des instruments

**Déjà livré, lot 39 :** quatre panneaux transparents, trois vitres indépendantes,
effets locaux de ciel statique sous ALS, réglages discrets, clics du calage et de COM1
vérifiés, atlas et tutoriel. Aucune réflexion dynamique du terrain annoncée.

- [x] **V40-01** Étendre le banc : soleil relatif devant/derrière, vue pilote et oblique, vue extérieure, forces 0/1/réglées. Enregistrer les réglages et restaurer toutes les vues visitées.
- [x] **V40-02** Inspecter les captures : aiguilles, ficelle et terrain visibles ; aucun panneau disparu ni scintillement observé dans cette matrice. Consigner les angles testés.
- [x] **V40-03** Essayer le repli sans ALS dans une séance séparée ; ne pas modifier les préférences globales de l'utilisateur.
- [x] **V40-04** Tenter une mesure sans limitation de cadence, avec paramètres documentés. Si le pilote graphique impose encore un plafond, publier cette limite et laisser la mesure du coût GPU ouverte.
- [x] **V40-05** Documenter pour le débutant le protocole, les comparaisons illustrées et les limites ; mettre à jour les preuves du paquet.

**Réussite :** la matrice d'angles et de lumière est illustrée, les commandes restent
utilisables, les erreurs observées sont corrigées ; aucune promesse de performance
universelle à partir d'une machine.

### VIS-02a — références de l'appareil C-FYLP

**Déjà livré :** choix C-FYLP confirmé, registre des recherches, distinction entre
photos historiques et peinture actuelle non attestée.

- [x] **L40-01** Compléter la recherche de vues identifiées et datées : flancs, ailes, dérive, dessus/dessous. Vérifier directement les sources accessibles et consigner les droits.
- [x] **L40-02** Dresser la matrice « confirmé / estimé / inconnu » des couleurs, emplacements, inscriptions et dimensions. Séparer les références de la livrée de celles du cockpit.
- [ ] **L40-R** Obtenir une couverture photographique récente suffisante pour certifier la livrée actuelle ; reste en attente si la recherche ne l'établit pas.

### VIS-02b — surfaces et peinture

**Déjà livré :** fuselage jaune/bleu provisoire, C-FYLP lisible des deux côtés,
plaque du cockpit, affichage réversible et sources éditables originales.

- [x] **L40-03** Étendre les UV aux surfaces pertinentes (ailes, empennages et spoilers), avec grille de contrôle sélectionnable et vérification des symétries et inversions.
- [x] **L40-04** Intégrer une peinture originale cohérente, sans logo ou marquage non sourcé ; conserver distinctement peinture de développement et variante provisoire.
- [x] **L40-05** Vérifier les raccords et l'animation des spoilers rentrés/sortis, vues dessus/dessous et deux distances. Corriger toute séparation entre peau et pièce mobile.
- [x] **L40-06** Illustrer chaque famille de pièces dans le tutoriel, actualiser aperçu et démonstration vidéo.
- [ ] **L40-R2** Reproduire les marquages exacts et leur placement à partir de L40-R, sans présenter les estimations comme des mesures.

### VIS-04a — références des tenues

**Déjà livré :** choix bleu devant / vert derrière, Rodolphe Pagé et Roméo Vachon,
CEC St-Jean, référence officielle C5B, écussons de projet et ailes fictives désactivées.

- [x] **E40-01** Vérifier séparément les références de la tenue de cadet et de celle d'officier ; produire une fiche comparative coupe/poches/insignes/harnais avec provenance et incertitudes.
- [ ] **E40-R** Confirmer les grades, qualifications et écussons exacts avant toute attribution ; aucune déduction à partir des seuls noms.

### VIS-04b — posture, lisibilité et performance des occupants

**Déjà livré :** deux corps détaillés, vêtements et harnais, noms, cou/visage et
manches raccordés ; tête et cou avant masqués dans la vue pilote ; visibilité
indépendante liée aux masses existantes, sans double comptage dans le FDM.

- [x] **E40-02** Contrôler les dégagements tête/verrière, pieds/plancher et mains/commandes à partir des coordonnées du modèle ; corriger les traversées constatées et expliquer les mesures.
- [x] **E40-03** Vérifier en gros plan les étiquettes et pièces de harnais ; adapter la posture et consigner les gestes non animés plutôt que promettre un contact permanent avec les commandes.
- [x] **E40-04** Construire un niveau de détail simplifié pour les vues éloignées, conserver les mêmes conditions de masse et de visibilité ; tester la transition sans duplication.
- [x] **E40-05** Vérifier intérieur/extérieur, occupants absents/présents, commandes aux butées et performances ; produire les captures et l'atlas des pièces modifiées.
- [x] **E40-06** Synchroniser la recette complète du tutoriel et ses explications simples ; conserver les inconnues réglementaires dans le registre de références.

### Intégration et publication de l'incrément 40

- [ ] **I40-01** Reconstruire depuis le tutoriel ; contrôler les dépendances, les UV, les niveaux de détail et les éléments mobiles avec des tests adaptés.
- [x] **I40-02** Corriger le centrage des vues extérieures sur un repère du modèle (sans déplacer le modèle ni le centre de gravité), puis vérifier le paquet final dans FlightGear ; actualiser description, aperçu, tutoriels, README, CHANGELOG et validation.
- [x] **I40-03** Publier commits, paquet, images, vidéo et atlas sur GitHub ; vérifier intégrité des fichiers et contrôles automatiques.

**Mesure encore ouverte :** isoler le coût GPU hors du plafond proche de 60 Hz (V40-04). Les mains restent fixes ; aucun contact animé permanent avec les commandes n’est validé.

Les références exactes manquantes restent ouvertes même si le lot technique est
livré. Aucun critère n'est coché sur la seule base d'une génération de fichiers.

## Autres travaux ouverts

| Priorité | Lot | Prochaine action / dépendance |
|---|---|---|
| P1 | VIS-01t | Confirmer Ctrl+L au clavier physique lorsque la checklist est fermée ; petits formats supplémentaires et autres versions |
| P1 | VIS-01e | Obtenir les relevés physiques de verrière, porte et sections avant de déplacer les stations |
| P2 | AUD-01d | Diagnostiquer le pavé numérique par comparaison avec un champ standard |
| P2 | AUD-02c | Tester installation et lancement sur Linux natif |
| P2 | AUD-13/14 | Consolider construction et validation automatiques des paquets publiés sur tag |
| P2 | AUD-01a/03/09 | Identifier pesée et repères ; comparer polaire, masses et vitesses aux références |
| P2 | AUD-05/06 | Contacts, frein, treuil, remorquage et largage avec essais séparés |
| P2 | AUD-10 | Sourcer urgences GASP/VEST et GPAS/PTES et inspections ; ne pas automatiser une procédure non disponible |
| P2 | AUD-07/08/12 | Maintenabilité, pause, reinitialisation et restauration des bancs |
| P2 | AUD-16 | Faire reconstruire le projet par un débutant sans aide orale |
| Futur | AUD-04 | Vol lent, décrochage et autorotation après validation des données de base |
| Futur | VIS-03 | Poste arrière interactif et variantes après le poste avant ; distinct des personnages VIS-04 |
| Futur | AUD-17/15 | Documentation anglaise maintenue et éventuelle candidature au hangar officiel |

## Travaux terminés et preuves

- Enveloppe et contrôle des proportions VIS-01a à d : [fiches de construction](docs/construction/14-enveloppe.md). Relevés VIS-01e toujours attendus.
- Finition et relief des instruments VIS-01f à o : [atelier de peinture](docs/construction/06-peinture.md). Les anciens titres « en cours » sont historiques.
- Bilinguisme VIS-01p, cartes VIS-01q et recettes VIS-01r/s : [atelier des listes](docs/construction/05-listes.md). Formulation française officielle et urgences restent distinctes.
- VIS-01t : souris, correction 1024 × 600, tutoriel et paquet [checklists-usage-37](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/checklists-usage-37) ; complément clavier indiqué plus haut.
- Profondeur AUD-01b, occupants AUD-01c, paquet AUD-02a et sélecteur AUD-02b : [archive et preuves](docs/planification/archive-roadmap-2026-11-17.md).
- Vol filmé à CYJN : [validation](docs/validation.md). Les essais d’affichage ne valident pas la physique du vol.

## DOC-01 — Règles de rédaction accessibles

Cette règle s'applique à toute nouvelle documentation et aux passages révisés. Consulter le [guide de rédaction](docs/guide-redaction.md).

- [x] **DOC-01a** Conserver le kit, vérifier ses liens et télécharger les 14 ressources ; relever leur version, leur statut et leur empreinte.
- [x] **DOC-01b** Écrire le guide de rédaction : WCAG 2.2 et 3.1.5, CAN-ASC-3.1:2025, repères scolaires du Québec et Simple French ; distinguer exigences et choix du projet.
- [x] **DOC-01c** Relier le guide aux consignes des contributeurs et des agents ; fournir une grille de relecture et un exemple de tâche.
- [ ] **DOC-01d** Faire essayer un prochain tutoriel à un lecteur débutant ; noter les obstacles et les corrections. Ne pas déclarer une conformité globale sans audit.

## Suivi et contributions

[Issues GitHub](https://github.com/steveprudhomme/sw233-flightgear/issues) · [Jalons](https://github.com/steveprudhomme/sw233-flightgear/milestones) · [Backlog des audits](docs/planification/backlog-audits.md) · [CONTRIBUTING](CONTRIBUTING.md).

Les codes AUD/VIS sont des identifiants documentaires, pas des numéros de tickets. Responsables recherchés : références Cadets, artistes 3D, texture, testeurs Linux et lecteurs débutants. À chaque lot : plan et commit préalables, réalisation, preuves natives, tutoriel illustré, tests adaptés, MD et publication. Ne cocher que les résultats vérifiés ; ne pas ajouter une copie du journal de travail à la fin de cette synthèse.


### Réserves de validation du lot44

- [ ] **FG-44-01** Diagnostiquer la fermeture de FlightGear 2024.1.7 lors de la commande de réinitialisation complète. Reproduite aussi sur alpha.1 ; le signal de remise à zéro de la verrière fonctionne séparément.
- [ ] **C44-08** Faire confirmer la course et les cotes des charnières sur l’appareil de référence. Les 100 degrés restent une estimation.
- [ ] **C44-09** Faire accepter la ressemblance et essayer le tutoriel26 avec un lecteur débutant.

C44-05 reste ouvert uniquement pour la réinitialisation complète. Les 30 captures,
les 14 contrôles natifs et les états de checklist FR/EN sont réalisés.
VIS-05c.1 et VIS-05c.3 restent ouverts pour leurs réserves ; cela ne signifie pas que
l’ouverture avant reste à programmer. La porte arrière reste fixe et constitue un travail distinct.

**Publication lot44 :** [0.1.0-alpha.2](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.2), source `9888552`, 44 fichiers vérifiés par SHA-256. Contrôles Python 3.11/3.13 réussis ; tutoriel publié. Les réserves ci-dessus restent ouvertes.


### Lot45 — raccord du vitrage central et dossier arrière

Demande du 17 novembre 2026 : vitrage contre les rebords d’aile, bande bleue à la jonction,
faces intérieures grises et dossier arrière moulé pour la silhouette humaine.
Préversion prévue : `0.1.0-alpha.3`. Plan à commiter avant modification.

- [x] **R45-01** Reprendre DET-02/03/06/09 ; comparer le vitrage actuel aux racines d’aile et identifier les écarts. Distinguer formes observées et cotes estimées.
- [x] **R45-02** Partager le contour de raccord aile/vitrage ; supprimer le jour visible et poser deux bandes bleues continues.
- [x] **R45-03** Fermer les faces internes des racines d’aile avec un habillage gris visible depuis la place arrière.
- [x] **R45-04** Donner au dossier gris arrière un relief pour le torse, les épaules et la tête. Préserver le passage de sangle et vérifier les dégagements avec l’occupant.
- [x] **R45-05** Comparer avant/après dans FlightGear : dessus, trois-quarts, intérieur arrière ; occupants présents/absents et verrière ouverte/fermée. Vérifier les commandes existantes.
- [x] **R45-06** Ajouter un tutoriel illustré selon le guide de rédaction ; synchroniser les recettes, tester, publier le paquet SemVer et actualiser les MD/GitHub.

La fidélité des dimensions et l’acceptation visuelle restent à confirmer avec le mainteneur.
Ce lot ne clôt pas la reconstruction générale des ailes ni le détail complet des harnais.

- [ ] **R45-07 — référence à confirmer** Identifier la possible grille d’aération signalée par le mainteneur. Distinguer plaque d’instructions et ouverture ; ne pas créer de conduit dans l’aile sans référence concordante.


**Précision du mainteneur — R45-07 :** ouverture à la jonction de l’aile gauche seulement,
avec un aspect de filtre ; fonction d’aération encore hypothétique. Ajouter une représentation visuelle à gauche,
sans symétrie à droite ni simulation de circuit d’air. R45-04 comprend le passage noir en demi-lune
et la sangle verte derrière le passager ; les ancrages cachés restent inconnus.

**Bilan lot45 :** géométrie et essais réalisés ; [tutoriel27](docs/construction/27-raccords-arriere.md). R45-07 reste ouvert pour confirmer la fonction, la forme et les dimensions de l’ouverture gauche. Sa représentation visuelle est réalisée. Acceptation visuelle et relevés physiques toujours attendus.

**Publication :** [0.1.0-alpha.3](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.3), source `16e17d6`. Les 51 fichiers publiés correspondent aux empreintes SHA-256 locales. Le paquet contient son aperçu natif et son manifeste vérifié.

### Lot46 — corriger la limite de la verrière mobile

Correction demandée sur la photo DET-03 : la partie mobile rejoint la racine d’aile.
Le cadre transversal ajouté au milieu du vitrage ne correspond pas à cette référence.
Préversion prévue : `0.1.0-alpha.4`. Plan préalable à la modification.

- [x] **C46-01** Déplacer la séparation fixe/mobile au bord avant de l’aile, à la station 1,99 m du modèle ; conserver le vitrage entre les ailes fixe.
- [x] **C46-02** Supprimer les arceaux intermédiaires aux stations 1,55 et 2,13 m ; conserver uniquement les cadres périphériques utiles.
- [x] **C46-03** Ajuster l’axe latéral et les charnières à la longueur corrigée ; vérifier les états fermé, intermédiaire et ouvert dans FlightGear.
- [x] **C46-04** Tester la limite du vitrage et l’absence de cadre central ; synchroniser les recettes et documenter avec des captures comparables.
- [x] **C46-05** Publier le paquet SemVer et les preuves ; vérifier GitHub et garder les cotes réelles à confirmer.

La station et l’angle de 100 degrés restent des estimations. La photo justifie la découpe et l’absence d’arceau central, pas des mesures exactes.

**Précision photographique — lot46 :** aligner la cloison arrière sur le hauban entouré par le mainteneur, en vue de profil. Le « tiers de l’aile » était un repère approximatif.

- [x] **C46-06** Archiver l’image annotée ; rapprocher la cloison, la fin du vitrage arrière et le début de la coque jaune du repère du hauban. Déplacer ensemble le siège arrière, le personnage et la sangle pour préserver leur dégagement. Conserver le dossier moulé. Contrôler les profils avec et sans personnage ; ne pas modifier les masses physiques.

- [x] **C46-07** Reproduire le montant arrière incliné et le léger bombé de la verrière avant sa descente vers l’aile, selon la seconde annotation. Conserver le contact des bords du vitrage central avec les ailes. Documenter l’inclinaison et le bombé comme estimations photographiques, puis comparer le profil fermé et ouvert.

**Complément C46-06 :** l’annotation verte confirme que le vitrage central fixe se termine vers le premier tiers de l’aile, près du hauban. La partie mobile se termine au montant incliné avant cette zone.

### Détails photographiques à réaliser après le lot46

- [ ] **EXT-47a** Reproduire l’antenne radio blanche signalée sur la photo annotée : position, inclinaison, section et fixation à relever. Ne pas confondre cette pièce avec le tube de Pitot du nez.
- [x] **EXT-47b** Reproduire les deux petites roues d’aile, une à chaque extrémité, avec leurs supports. Comparer les vues des deux côtés ; dimensions et fixations à confirmer. Distinguer ces pièces de la roue principale et de la roulette arrière. La vue `roue-aile-support-annote.png` précise une petite roue noire portée par un support jaune incliné sous l’aile. Relever séparément le pneu, le moyeu, le support, son angle et sa fixation ; ne pas remplacer cet ensemble par un simple disque collé à l’aile. Les dimensions et les détails masqués restent à confirmer.
- [ ] **EXT-47c** Illustrer chaque pièce dans le tutoriel et vérifier les deux côtés dans FlightGear avant publication.
- [ ] **EXT-47d** Ajouter la petite poignée tubulaire à l’avant du nez, signalée par le mainteneur pour saisir l’appareil à la main. Relever sa position, sa longueur, son diamètre et sa fixation ; distinguer cette pièce du tube de Pitot.
- [ ] **EXT-47e** Ajouter le dispositif d’accrochage du câble sous le nez, entouré sur la photo. Reproduire sa forme visible et son raccord avec l’anneau du câble. Confirmer le type de crochet et son usage en remorquage aérien ou au treuil avant de lui attribuer un fonctionnement ; relier toute animation future aux essais AUD-05/06.
- [ ] **EXT-47f** Ajouter le petit marchepied sur le flanc du fuselage, sous le cockpit, à gauche du logo dans la photo `marchepied-cockpit.png`. Reproduire le court support saillant, sa surface sombre et son extrémité jaune visibles. Relever la position, les dimensions et la fixation ; confirmer le côté de l’appareil et la présence éventuelle d’un second marchepied avant toute duplication. Illustrer la pièce dans le tutoriel et comparer son placement dans FlightGear.


Pour EXT-47d/e : illustrer chaque pièce dans le tutoriel, comparer les vues de profil et de dessous dans FlightGear, puis actualiser les MD et les preuves. Référence locale : `docs/references/originaux/details-lot-02/poignee-accrochage-nez-annote.png`.


Référence locale conservée : `docs/references/originaux/details-lot-02/antenne-roues-ailes-annote.png`.
Les deux annotations du mainteneur identifient l’antenne blanche et une roue d’aile ; la présence des roues des deux côtés est précisée par le mainteneur.

**État lot46 :** correction technique en cours de revue ; [tutoriel28](docs/construction/28-silhouette-verriere.md). La première silhouette a été rejetée ; une courbe continue remplace le bombé local. Ne pas cocher la validation visuelle ni publier alpha.4 tant que la forme reste contestée. EXT-47 est planifié, pas réalisé.

### Correction prioritaire de silhouette — fuselage arrière

- [ ] **VIS-48a** Relever le contour supérieur du fuselage en vue de profil, de la sortie de l’aile jusqu’au pied de la dérive, selon le trait rouge fourni. Choisir deux repères et une pente constante ; confirmer les cotes sur des vues complémentaires.
- [x] **VIS-48b** Remplacer la bosse et le creux actuels du raccord arrière par une ligne supérieure droite, inclinée vers la queue. Assurer la continuité avec la zone sous l’aile et le pied de la dérive. Préserver les sections transversales : une ligne droite en profil ne signifie pas un fuselage entièrement plat.
- [x] **VIS-48c** Contrôler le contour inférieur et les flancs sur les photos avant de modifier leurs formes. Vérifier aussi les bandes de livrée après la correction de géométrie.
- [x] **VIS-48d** Comparer avant/après dans FlightGear en profil et trois-quarts ; ajouter des contrôles de rectitude du contour, synchroniser les recettes et illustrer le tutoriel. Ne pas déclarer la silhouette validée sur les seuls tests techniques.

Référence locale conservée : `docs/references/originaux/details-lot-02/fuselage-arriere-rectiligne-annote.png`.
Cette correction de forme est prioritaire sur les petits accessoires EXT-47. Le trait annoté porte sur le contour supérieur visible, pas sur les dimensions exactes ni toutes les sections du fuselage.

### VIS-49 — porte du passager arrière

La porte arrière reste fixe dans le modèle actuel. Ce chantier est distinct de l’ouverture de la verrière avant.
Le mainteneur précise une ouverture « à l’envers », interprétée ici comme une ouverture vers l’arrière, et un contour oblique.

- [x] **VIS-49a** Relever le contour oblique du panneau jaune et du vitrage arrière sur les deux photos annotées. Respecter la partie basse effilée et les raccords avec le seuil, l’aile et la cloison. Ne pas remplacer cette porte par un rectangle vertical.
- [ ] **VIS-49b** Identifier le côté de l’appareil, les charnières, leur axe, le verrou et la course. Confirmer le mouvement vers l’arrière sur une vue de la porte ouverte ; les deux photos seules ne montrent pas toute sa trajectoire.
- [ ] **VIS-49c** Séparer les pièces mobiles et fixes après confirmation du mécanisme : panneau, vitrage, cadres, joints et fixations. Préserver la continuité de la bande bleue lorsque la porte est fermée.
- [x] **VIS-49d** Ajouter une commande d’ouverture et de fermeture au sol, distincte de la verrière avant. Vérifier les collisions avec l’aile, le hauban, le siège, le passager et la verrière ; vérifier les états intermédiaires et le verrouillage.
- [x] **VIS-49e** Documenter chaque pièce et le mouvement dans le tutoriel avec images et texte simple. Comparer dans FlightGear, ajouter les tests adaptés et actualiser les MD et les états de checklist concernés avant publication.

Références locales : `docs/references/originaux/details-lot-02/porte-arriere-bord-annote.png` et `porte-arriere-oblique-annote.png`.
Les dimensions, l’axe exact et la course restent à confirmer. Réaliser ce chantier après stabilisation des raccords du cockpit et du fuselage.

### VIS-50 — ouvertures et tableau plastifié à la racine d’aile

Ce gros plan complète R45-07 ; il ne confirme pas encore une fonction d’aération.
Le type du tableau reste à identifier : masse et centrage (poids et centrage), décrochage ou autre tableau. Le mainteneur demande de vérifier le manuel avant de conclure. Son texte est trop peu lisible sur la photo pour être transcrit fidèlement.

- [ ] **VIS-50a** Relever les deux zones entourées de chaque côté du tableau, leurs contours et leur position dans l’habillage intérieur de la racine d’aile. Confirmer s’il s’agit d’ouvertures, de trappes ou d’autres éléments, et leur fonction. Comparer avec la grille provisoire du lot45 avant de la corriger ; ne pas créer une seconde installation par simple duplication.
- [ ] **VIS-50b** Ajouter le tableau plastifié signalé : support rectangulaire, bordure claire, épaisseur, fixations aux coins et emplacement observés. Respecter son orientation par rapport au panneau intérieur et à l’aile.
- [ ] **VIS-50c** Revoir le manuel du SGS 2-33 et les instructions d’exploitation Cadets pour identifier le tableau présent à cet emplacement. Comparer les tableaux de masse et centrage, de chargement et de décrochage avec le titre, les axes, les unités et la disposition visibles. Consigner le document, son édition, la page et la figure retenues. Obtenir une vue plus lisible si le manuel ne permet pas de trancher. Confirmer le type du tableau avant de reproduire son contenu ; ne pas inventer les valeurs ni utiliser des données propres à un autre appareil sans vérification.
- [ ] **VIS-50d** Prévoir une texture lisible et un reflet discret du revêtement plastifié. Vérifier le résultat depuis la place arrière dans FlightGear ; illustrer séparément les ouvertures et le tableau dans le tutoriel, puis actualiser les MD et les preuves.

Référence locale conservée : `docs/references/originaux/details-lot-02/ouvertures-tableau-decrochage-annote.png`.
Les deux cercles désignent des détails dans le même panneau ; ils ne prouvent pas la présence d’un équipement identique dans l’autre aile. R45-07 reste ouvert jusqu’à identification.

#### Exécution VIS-48 — contour supérieur rectiligne

Plan préalable du 17 novembre 2026. Travail sur la branche de revue du lot46 ; alpha.4 reste en préparation.

- [x] **VIS-48a.1** Conserver un paquet avant modification et relever le sommet de chaque section du maillage entre la sortie d’aile et la queue.
- **VIS-48a.2 — Remplacé / Superseded :** Utiliser les repères existants du modèle : sortie d’aile à x = 3,56 m et extrémité de coque à x = 7,61 m. Relier leurs hauteurs actuelles par une droite ; indiquer que ces cotes sont estimées, et non mesurées sur la photo.
- [x] **VIS-48b.1** Remplacer uniquement le contour supérieur arrière par cette pente constante ; conserver les raccords de bord, la symétrie et les sections transversales. Vérifier la jonction avec la dérive.
- [x] **VIS-48c.1** Comparer le bas de coque et les flancs avec le paquet précédent ; vérifier l’absence de changement involontaire et les textures de livrée dans le paquet final.
- [x] **VIS-48d.1** Ajouter un test sur les sommets exportés : rectitude, continuité au bord de fuite et extrémité arrière. Exécuter les tests de fermeture de coque, les tests de régression et la reconstruction du tutoriel.
- [x] **VIS-48d.2** Comparer avant/après dans FlightGear avec les mêmes vues de profil gauche/droit et trois-quarts ; contrôler aussi l’ouverture de verrière.
- [x] **VIS-48d.3** Ajouter un atelier illustré pour débutant, le bilan des contrôles et les limites ; actualiser le ROADMAP, le CHANGELOG et la proposition GitHub. Garder l’acceptation de la silhouette complète ouverte.

**Complément VIS-48a / VIS-50c :** conserver la page « WEIGHT AND BALANCE CALCULATIONS SGS 2-33 or 2-33A », exemple de numéro de série369. Relever les stations du bord d’attaque à la racine (66,34 pouces), des centres de gravité pilote avant (43,80) et arrière (74,70), et les distances du train. Confirmer l’origine Sta.0 et la convention avant toute conversion en coordonnées du modèle. Ne pas appliquer les masses de cet exemple à C-FYLP. La page apporte une référence de masse et centrage, sans prouver que le tableau photographié dans le cockpit est celui-ci.


#### Complément dimensionnel du manuel — VIS-48a.3 à a.6

- [x] **VIS-48a.3** Identifier les pages du manuel de pièces et entretien fourni, conserver son empreinte et relever uniquement les cotes lisibles.
- [x] **VIS-48a.4** Comparer les stations, la longueur et l’envergure aux références déjà utilisées. Séparer les dimensions de construction des bras de masse et centrage.
- [x] **VIS-48a.5** Documenter les conversions, l’origine des coordonnées et les écarts. Corriger seulement les dimensions dont la correspondance avec le modèle est établie.
- [x] **VIS-48a.6** Illustrer les repères dimensionnels et le résultat dans FlightGear. Conserver les hauteurs non cotées comme estimations et publier les preuves avec VIS-48.


Bilan VIS-48 : [atelier 29](docs/construction/29-dimensions-et-fuselage.md) et [preuves](docs/validation/fuselage-lot48.md).
Le manuel confirme la corde maximale de 1,524 m et l’envergure du stabilisateur de 2,3622 m ; ces cotes sont appliquées.
Le repère de sortie d’aile est maintenant x = 3,514 m. Il remplace l’estimation antérieure de 3,56 m dans VIS-48a.2.
Les sous-étapes techniques sont réalisées ; VIS-48a et l’acceptation visuelle globale restent ouverts.

- [ ] **DIM-51a** Recaler Sta.0, le nez géométrique et les stations du train sans confondre repères de masse et surfaces.
- [ ] **DIM-51b** Vérifier la hauteur totale de 2,8321 m avec une assiette documentée ; identifier les points extrêmes.
- [x] **DIM-51c** Rechercher les cotes de verrière et de structure dans les autres sections du manuel ; citer les pages utiles.


#### Exécution DIM-51 — repères, train et hauteur

- [x] **DIM-51.1** Conserver le paquet VIS-48 comme référence ; inventorier les coordonnées du train, de l’aile et de la dérive.
- [x] **DIM-51.2** Lire les sections structure, train et verrière du manuel. Relever les pages et distinguer cotes, schémas et hypothèses.
- [x] **DIM-51.3** Calculer les distances du train depuis le bord d’attaque, indépendantes du choix de Sta.0. Comparer aux objets visuels et aux contacts de vol.
- [x] **DIM-51.4** Mesurer l’encombrement vertical du modèle et l’assiette native. Déterminer si la hauteur du manuel peut être appliquée sans déformer une pièce arbitrairement.
- [x] **DIM-51.5** Corriger uniquement les correspondances établies. Ajouter des contrôles adaptés ; garder explicites les cotes non résolues.
- [x] **DIM-51.6** Vérifier dans FlightGear avec des captures natives ; rédiger l’atelier illustré, synchroniser les MD et publier la branche sur GitHub.

La verrière conserve son statut de silhouette à faire accepter. Ce lot ne valide pas ses dimensions par déduction des bras des occupants.


Bilan DIM-51 : [atelier 30](docs/construction/30-reperes-et-train.md) et [registre technique](docs/references/dimensions-lot51.md).
Les six sous-étapes d’audit sont réalisées. DIM-51a/b restent ouverts pour le recalage absolu et la hauteur physique.
DIM-51c a fourni les pages E12–E17 ; aucune cote extérieure exploitable de verrière n’y a été relevée.
Les roues visibles suivent les différences de stations A12 ; seuls leurs deux objets ont changé.

- [x] **DIM-52a** Établir une transformation commune entre maillage, repères de centrage et modèle de vol. Documenter les contacts associés aux roues ou aux patins.
- [x] **DIM-52b** Recaler les contacts physiques et les hauteurs avec des essais de pose, roulage et stabilité ; éviter une correction par translation seule.
- [ ] **DIM-52c** Confirmer les conditions de mesure de la hauteur totale avant de modifier la dérive, le train ou le fuselage.

#### Exécution DIM-52 — contacts physiques et pose au sol

- [x] **DIM-52.1** Relever les axes, le repère visuel et les contacts actuels. Conserver une mesure avant correction.
- [x] **DIM-52.2** Établir la correspondance entre les points du maillage et les coordonnées du modèle de vol. Séparer ce raccord du datum constructeur encore incertain.
- [x] **DIM-52.3** Recaler les contacts des roues et du patin dans la recette reproductible. Conserver les réglages de suspension comme estimations documentées.
- [x] **DIM-52.4** Tester la pose, la stabilité et le roulage avec JSBSim, puis observer le résultat dans FlightGear. Vérifier aussi la commande de verrière au sol.
- [x] **DIM-52.5** Mesurer la hauteur dans une assiette connue. Garder DIM-52c ouvert si les conditions constructeur restent inconnues.
- [x] **DIM-52.6** Ajouter un atelier illustré et les preuves. Vérifier la reconstruction, mettre à jour les MD et pousser la branche de travail sur GitHub.

Ce lot conserve la version de travail 0.1.0-alpha.4. La silhouette de verrière reste à faire accepter.


Bilan DIM-52 : [atelier 31](docs/construction/31-contacts-sol.md) et [preuves](docs/validation/contacts-lot52.md).
Les appuis suivent le maillage ; la pose et une impulsion de roulage sont vérifiées dans FlightGear.
Le raccord de repères reste interne au projet. Le datum constructeur et la hauteur restent non résolus.
DIM-52.5 clôt la mesure de ce lot ; DIM-52c reste ouvert pour les conditions constructeur.

- [x] **DIM-53a** Réduire le résidu du pneu rigide (environ 2,73 cm sur le banc) avec une représentation de la compression et de la largeur.
- [x] **DIM-53b** Reprendre les appuis latéraux après la construction des roues de bout d’aile EXT-47 ; vérifier leur roulage.

#### Exécution DIM-53a — pneu principal au sol

- [x] **DIM-53a.1** Conserver les mesures DIM-52 et séparer la compression du ressort de l’effet de largeur du pneu incliné.
- [x] **DIM-53a.2** Ajouter une animation du pneu liée au contact réel et à l’assiette. Définir les limites et le retour au repos en vol.
- [x] **DIM-53a.3** Tester les deux inclinaisons, le roulage, l’absence de contact et les valeurs manquantes. Mesurer le dégagement après animation.
- [x] **DIM-53a.4** Comparer les gros plans avant/après dans FlightGear et vérifier la verrière au sol.
- [x] **DIM-53a.5** Rédiger l’atelier illustré selon le guide, reconstruire les fichiers et exécuter les contrôles.
- [x] **DIM-53a.6** Enregistrer le résultat et mettre à jour GitHub. Conserver les limites non résolues au ROADMAP.

Ce lot concerne le pneu principal. Les roues d’aile et la hauteur constructeur restent dans leurs lots dédiés.


Bilan DIM-53a : [atelier 32](docs/construction/32-pneu-au-sol.md) et [preuves](docs/validation/pneu-lot53.md).
La roue principale suit la compression et compense son bord inférieur lorsqu’elle penche.
Les quatre cas sur sol plat donnent un résidu inférieur à 0,01 mm après stabilisation.
Le roulage natif et l’ouverture au sol sont vérifiés. Le modèle conserve la version de travail 0.1.0-alpha.4.

- [x] **DIM-53c** Étendre le raccord du pneu à la normale d’un terrain fortement incliné ; évaluer une déformation du caoutchouc si nécessaire.

#### Exécution DIM-53c — pneu et terrain incliné

- [x] **DIM-53c.1** Identifier une mesure native de la pente au point de contact ; vérifier ses axes et les données absentes.
- [x] **DIM-53c.2** Adapter la suspension visuelle à la normale du terrain. Conserver un comportement défini sans terrain chargé ou sans contact.
- [x] **DIM-53c.3** Comparer le résultat à un calcul indépendant sur des pentes longitudinales, latérales et combinées, dans les deux sens.
- [x] **DIM-53c.4** Vérifier dans FlightGear avec un terrain incliné identifiable et des captures avant/après ; contrôler aussi le sol plat et la verrière.
- [x] **DIM-53c.5** Documenter les actions, les images, les sources et les limites selon le guide ; vérifier les tests et la reconstruction.
- [x] **DIM-53c.6** Enregistrer la correction et mettre à jour GitHub, en conservant la version de travail non publiée.

Bilan DIM-53c : [atelier 33](docs/construction/33-pneu-pentes.md) et [preuves du lot54](docs/validation/pneu-pentes-lot54.md).
Sept rampes natives sont vérifiées en pose imposée ; le roulage physique est vérifié à CYJN.
La déformation du caoutchouc reste une amélioration possible, sans nécessité démontrée sur ces plans.
Les surfaces irrégulières et le roulage dynamique sur forte pente restent à explorer.


### Session autonome du 2 décembre 2026

Quota initial relevé : 100 % restant. Arrêter au premier contrôle à 75 % restant ou moins.
Vérifier le quota et enregistrer un commit à chaque étape achevée.
Les limites sont partagées avec les autres travaux du compte ; le compteur peut être retardé.
Conserver les validations utilisateur ouvertes et la version 0.1.0-alpha.4 non publiée.

#### DIM-53d — roulage sur pente

- [x] **DIM-53d.1** Préparer une scène native et un relevé synchronisé du contact, de la pente, du déplacement et de la vitesse.
- [x] **DIM-53d.2** Exécuter des essais physiques en montée, en descente et en travers ; distinguer contact, glissement et perte de contact.
- [x] **DIM-53d.3** Examiner les transitions et les rebonds ; corriger un défaut démontré, puis vérifier le cas concerné.
- [x] **DIM-53d.4** Ajouter les preuves et un atelier illustré selon le guide ; reconstruire et vérifier le paquet.
- [x] **DIM-53d.5** Mettre à jour GitHub et vérifier les contrôles automatiques.

#### Suite autorisée, selon le quota disponible

1. Relever les deux roues d’aile et leurs supports dans les photos et le manuel (EXT-47b).
2. Construire les pièces, documenter les dimensions estimées et comparer les deux côtés dans FlightGear (EXT-47b/c).
3. Ajuster les appuis latéraux et vérifier leur roulage (DIM-53b).
4. Poursuivre les petits équipements documentés du lot EXT-47, une pièce à la fois.
5. Laisser la silhouette de verrière et les fonctions non identifiées en attente de confirmation.

Chaque nouveau lot reçoit ses sous-étapes et un commit de plan avant modification.
Si une dépendance exige une décision du mainteneur, consigner le blocage et poursuivre une tâche indépendante autorisée.


### I18N-01 — Projet bilingue français–anglais

Demande du mainteneur du 2 décembre 2026. Ce chantier est planifié ; les traductions restent à réaliser.
Public : utilisateurs, lecteurs du tutoriel et contributeurs francophones ou anglophones.
But : permettre de comprendre et d'utiliser tout le projet dans les deux langues.

- [ ] **I18N-01.1** Inventorier tous les textes : fichiers Markdown, documentation, tutoriel, interface FlightGear, aides, messages et publications.
- [x] **I18N-01.2** Définir les dossiers, les noms de fichiers et les liens pour passer d'une langue à l'autre.
- [ ] **I18N-01.3** Établir un glossaire aéronautique français–anglais ; vérifier les termes techniques dans le manuel de maintenance.
- [ ] **I18N-01.4** Traduire les fichiers Markdown, notamment README, ROADMAP, règles de contribution et politique de versionnage.
- [ ] **I18N-01.5** Traduire toute la documentation et le tutoriel : étapes, explications, tableaux, légendes et textes alternatifs.
- [ ] **I18N-01.6** Prévoir des images compréhensibles dans chaque langue ; traduire leurs annotations lorsque nécessaire.
- [ ] **I18N-01.7** Traduire les textes visibles dans FlightGear, les aides et les messages destinés aux utilisateurs.
- [ ] **I18N-01.8** Adapter les contrôles de langage clair à chaque langue et vérifier l'accessibilité des deux parcours.
- [ ] **I18N-01.9** Vérifier les liens, les commandes et la reconstruction du projet depuis les deux versions du tutoriel.
- [ ] **I18N-01.10** Vérifier les deux langues dans FlightGear ; conserver des captures et faire relire les traductions.
- [x] **I18N-01.11** Définir le suivi des traductions : chaque changement signale les pages correspondantes à actualiser.
- [ ] **I18N-01.12** Mettre à jour GitHub et les documents de publication dans les deux langues, selon SemVer.

Conserver les identifiants techniques nécessaires au fonctionnement : chemins attendus, propriétés, commandes et noms d'API.
Expliquer ces identifiants dans les deux langues sans casser leur usage.
Les manuels et photos d'origine restent des sources ; distinguer toute traduction explicative d'un document constructeur.
Les normes françaises demandées continuent de s'appliquer à la version française.
L'accessibilité, la clarté des actions et la précision technique doivent aussi être vérifiées en anglais.
Prévoir un commit de plan avant chaque lot de traduction, puis un commit pour chaque étape vérifiée.


### CODE-01 — Révision du code et commentaires bilingues

Demande du mainteneur du 2 décembre 2026. Réviser progressivement tout le code du projet.
Public : contributeurs francophones et anglophones. Coordination avec I18N-01.

- [x] **CODE-01.1** Inventorier les modules, scripts, fichiers de simulation et recettes du tutoriel ; déterminer leur ordre de révision.
- [ ] **CODE-01.2** Réviser les calculs, les unités, les conversions et les axes ; rapprocher les dimensions du manuel de maintenance.
- [ ] **CODE-01.3** Examiner les animations, les contacts, les états manquants et les transitions ; relever les défauts avec un cas reproductible.
- [ ] **CODE-01.4** Ajouter des commentaires français–anglais détaillés aux fonctions, paramètres et passages complexes.
- [ ] **CODE-01.5** Expliquer les hypothèses, les limites et les raisons des choix ; distinguer les données constructeur des estimations.
- [ ] **CODE-01.6** Citer les pages du manuel pour les valeurs qui en proviennent ; nommer les autres sources vérifiées.
- [ ] **CODE-01.7** Synchroniser les commentaires du code et les recettes du tutoriel, puis vérifier la reconstruction.
- [ ] **CODE-01.8** Corriger les défauts démontrés par petits lots ; exécuter les vérifications utiles et les essais FlightGear concernés.
- [ ] **CODE-01.9** Documenter chaque lot, enregistrer ses preuves et son commit, puis mettre à jour GitHub.
- [ ] **CODE-01.10** Vérifier que les deux langues restent cohérentes lors des changements futurs.

Privilégier des commentaires utiles et précis : expliquer le sens et les raisons sans répéter chaque instruction évidente.
Documenter les entrées, les sorties, les unités, les effets et les erreurs possibles des fonctions importantes.
Conserver les identifiants requis par les outils et le simulateur.
Ne pas déclarer le code entièrement révisé avant la fin de l'inventaire et des contrôles.
Les nouveaux commentaires et les commentaires modifiés suivent désormais le format français–anglais.


Point de contrôle DIM-53d.1 : le relevé natif est préparé et ses huit contrôles ciblés passent.
Les premiers essais montrent un retard temporaire du pneu à la reprise de contact ; DIM-53d.3 reste ouvert.
La page PDF 20 / A12 du manuel a été relue : l'entraxe principal–roulette est de 196,25 pouces.
Les angles des rampes sont des conditions d'essai, sans valeur de réglage constructeur.
Fermer chaque instance FlightGear créée pour un essai, y compris après une erreur.


Point de contrôle DIM-53d.2 : sept rampes parcourues avec JSBSim, relevé à chaque image.
La reprise de contact présente un retard sur l'ancien paquet ; les mesures distinguent les pertes de contact.
Le relevé reste à moins de 15,36 m du centre de chaque rampe, loin de ses bords à 25 m.
L'horloge est arrêtée avant chaque capture ; le lanceur ferme ensuite sa propre instance FlightGear.
Les mesures brutes sont conservées dans `docs/validation/roulage-pentes-lot55.json`.


Point de contrôle DIM-53d.3 : le pneu est actualisé à chaque image, au lieu d'un intervalle de 0,05 seconde.
Sur les sept rampes, l'écart au calcul indépendant reste inférieur à 0,001 mm pendant les contacts mesurés.
La roue revient à son repos visuel sans contact. Les 90 tests locaux et la reconstruction du tutoriel passent.
Le résidu numérique ne mesure pas la fidélité d'un pneu réel. Les surfaces irrégulières restent à étudier.


Point de contrôle DIM-53d.4 : [atelier 34](docs/construction/34-roulage-pentes.md) et [rapport du lot55](docs/validation/roulage-pentes-lot55.md).
Les 34 contrôles natifs de pente, 24 de sol plat et 14 de verrière passent.
Les captures publiées montrent le sol horizontal et les pentes longitudinales ; les vues latérales restent masquées.
Les résultats latéraux sont numériques. Les surfaces irrégulières restent hors du périmètre vérifié.
Le lanceur ferme chaque instance de test ; le quota relevé après DIM-53d.3 était de 96 % restant.


#### Exécution EXT-47b/c — roues de bout d'aile, lot56

Consulter le manuel avant de choisir les dimensions ou les angles des supports.
Les photographies déterminent les formes visibles ; leurs mesures restent estimées en présence de perspective.

- [x] **EXT-47b.1** Rechercher les installations de roues de bout d'aile dans le manuel ; relever les pages, références et cotes disponibles.
- [x] **EXT-47b.2** Comparer les deux côtés et leurs supports aux photos ; séparer cotes constructeur, dimensions déduites et estimations.
- [x] **EXT-47b.3** Construire les roues et leurs supports dans la recette géométrique ; commenter les repères en français et en anglais.
- [x] **EXT-47b.4** Vérifier la symétrie utile, les dimensions et la reconstruction ; ne pas confondre les roues avec les anneaux visibles voisins.
- [x] **EXT-47c.1** Comparer les deux côtés dans FlightGear avec des captures natives ; fermer chaque séance après le test.
- [x] **EXT-47c.2** Ajouter l'atelier illustré, les références et les limites ; actualiser le ROADMAP et GitHub après vérification.

DIM-53b recevra ensuite son propre plan pour raccorder les contacts physiques aux roues construites.
Si le manuel ne fournit pas une cote, la nommer comme estimation avant toute construction.


Clôture DIM-53d.5 : les commits du lot55 et la description de la PR sont publiés sur GitHub.
Les exécutions 46824705243 et 46824696708 passent pour le commit a26fd57, en Python 3.11 et 3.13.
Le manifeste du paquet final est vérifié ; ses 20 fichiers de simulation correspondent au paquet testé.
La version reste 0.1.0-alpha.4 non publiée. Le travail se poursuit sur EXT-47b/c.


Relevé EXT-47b.1 : [pages H18–H19 et nomenclature](docs/references/roues-aile-lot56.md).
La boucle visible fait partie du ressort de l'ensemble 33208D-27.
Les pages consultées ne donnent pas les dimensions ou l'angle du support ; les prochaines valeurs seront des estimations explicites.


Relevé EXT-47b.2 : proportions photographiques et [paramètres estimés](docs/references/roues-aile-lot56.md#relevé-photographique-et-choix-de-maquette--ext-47b2).
Les supports jaunes et bleus correspondent à des références différentes ; le lot retient le jaune de la photo de détail.
Aucun diamètre ni angle n'est présenté comme une cote constructeur.


Construction EXT-47b.3 : douze objets ajoutés pour les deux ensembles ; les 95 objets antérieurs restent identiques.
La recette conserve la boucle de ressort continue, la jambe oblique, le support, le pneu, le moyeu et l'axe.
Les commentaires nouveaux sont bilingues et renvoient aux limites dimensionnelles des pages H18–H19.
La reconstruction du tutoriel réussit. Les contacts physiques restent ceux du lot55 à cette étape.


### DIM-53b — Raccorder les nouvelles roues au sol

Les 93 essais du lot56 révèlent deux échecs de contact au repos.
La roue d'aile descend environ 0,316 m sous le sol avec les anciens points.
Conserver ces tests et corriger le modèle physique avant publication.

- [x] **DIM-53b.1** Rapprocher les contacts des roues construites ; consulter H18–H19 et distinguer les estimations.
- [x] **DIM-53b.2** Corriger les deux contacts dans la recette ; expliquer les axes, unités et coefficients en français et en anglais.
- [x] **DIM-53b.3** Vérifier les deux inclinaisons au repos et le roulage ; conserver les seuils de pénétration.
- [x] **DIM-53b.4** Vérifier le rendu dans FlightGear, fermer la séance et ajouter les preuves au tutoriel.
- [x] **DIM-53b.5** Reconstruire le paquet, exécuter les contrôles puis publier les commits sur GitHub.

Les tests géométriques des roues vérifient la symétrie, les dimensions,
la fermeture du pneu et la jonction avec l'aile. Le contact physique est traité dans DIM-53b.

Contacts DIM-53b.1–3 : les trois essais de sol passent sans modifier leurs seuils.
Les coordonnées et les coefficients restent des estimations ; H18–H19 ne les cotent pas.

EXT-47c.1 : deux gros plans natifs vérifiés ; séance immobile sans physique, fermée après capture.
Ils valident la visibilité des pièces, pas leur appui sur le terrain.

Lot56 : 93 tests réussis, reconstruction fidèle et appui droit observé dans FlightGear.
Le résidu théorique du pneu d’aile rigide est de 4,7 mm ; ressort visuel non animé.

CODE-01.1 : [inventaire bilingue et ordre de révision](docs/developpement/revision-code.md).
La révision complète et la traduction de tous les commentaires restent à réaliser.


### CODE-01A — Banc d’essai du contact au sol

- [x] **CODE-01A.1** Relire les unités, la durée, les conditions initiales et le calcul du dégagement ; consigner les limites.
- [x] **CODE-01A.2** Commenter les fonctions et les calculs en français et en anglais ; refuser les durées et valeurs non valides.
- [x] **CODE-01A.3** Vérifier le refus des entrées erronées et les essais physiques existants ; documenter puis envoyer le commit.

Cette révision porte sur `tools/ground_bench.py`. Elle ne modifie pas les pièces ni les coefficients de vol.

Contrôles GitHub du lot56 (11cc042) : réussis sur les deux exécutions.
Paquet de l’essai natif au sol : manifeste vérifié.
La révision CODE-01A ultérieure ne change pas le contenu de l’appareil.


### CODE-01B — Lanceur des essais FlightGear

- [x] **CODE-01B.1** Examiner le chargement, l’identité de la séance et la fermeture après erreur.
- [x] **CODE-01B.2** Ajouter les commentaires français–anglais et vérifier l’identité avant toute commande.
- [x] **CODE-01B.3** Tester l’échec du chargement, une séance étrangère et la fermeture forcée ; documenter les résultats.
- [x] **CODE-01B.4** Exécuter un essai natif court, fermer la séance, puis publier le commit et ses preuves.

Fichiers concernés : `tools/rolling_session.py` et ses tests. Les dimensions et les angles du planeur ne changent pas.


### I18N-01A — Organisation des traductions et premiers guides

- [x] **I18N-01A.1** Inventorier les fichiers de texte suivis et distinguer documentation, interface et outils.
- [x] **I18N-01A.2** Définir les emplacements anglais et le suivi des sources traduites, sans doubler les recettes exécutées.
- [x] **I18N-01A.3** Traduire intégralement INSTALL, CONTRIBUTING et VERSIONING ; ajouter les liens réciproques.
- [x] **I18N-01A.4** Contrôler les liens locaux et détecter les traductions périmées ; tester ces contrôles.
- [x] **I18N-01A.5** Vérifier les commandes conservées, documenter les limites et publier les commits.

Les autres pages, l’interface et les illustrations annotées restent dans le plan I18N-01.
Les fichiers techniques gardent leurs noms. Les recettes de construction françaises restent les sources exécutables pendant cette première étape.

Organisation I18N : [règles et inventaire](docs/i18n/README.md). L’inventaire des fichiers précède la revue de chaque message et des images annotées.

I18N-01A : INSTALL, CONTRIBUTING et VERSIONING traduits ; six tests contrôlent le suivi, les liens et les blocs de commandes.
Les textes visibles de FlightGear et les autres pages restent à traduire.


### CODE-01C — Lanceur du paquet installé

- [x] **CODE-01C.1** Relire les empreintes, les ressources, les chemins et les arguments de lancement.
- [x] **CODE-01C.2** Commenter les contrôles en français et en anglais ; refuser un mode inconnu ou un port non entier dans l’API Python.
- [x] **CODE-01C.3** Tester les arguments refusés, le déplacement du paquet et les fichiers modifiés.
- [x] **CODE-01C.4** Fabriquer un paquet neuf, vérifier ses chemins sans lancement et documenter les résultats avant publication.

Les options de lancement valides et le modèle de l’appareil restent identiques. La validation native du lanceur d’essais demeure celle de CODE-01B.


### I18N-01B — Glossaire et premier atelier anglais

- [x] **I18N-01B.1** Revenir aux pages A12 et H18–H19 du manuel ; établir un premier glossaire avec les limites des termes.
- [x] **I18N-01B.2** Traduire intégralement l’atelier35, ses légendes et ses textes alternatifs ; conserver les images natives et les commandes.
- [x] **I18N-01B.3** Relier les deux langues, suivre la traduction dans le manifeste et vérifier la reconstruction française.
- [x] **I18N-01B.4** Documenter ce qui reste à traduire et publier le lot vérifié.

Cette traduction ne constitue pas un nouvel essai FlightGear ; elle décrit les preuves du lot56.

I18N-01B : premier glossaire du train fondé sur A12 et H18–H19 ; atelier35 traduit avec schéma anglais.
Le glossaire général et les autres ateliers restent à réaliser.


### I18N-01C — Accueil complet dans les deux langues

- [x] **I18N-01C.1** Distinguer l’état actuel des bilans historiques dans README, sans perdre les liens des anciens lots.
- [x] **I18N-01C.2** Traduire README intégralement, y compris les légendes et les limites ; conserver les références de publication.
- [x] **I18N-01C.3** Relier les accueils et contrôler leurs fichiers locaux ainsi que leur synchronisation.
- [x] **I18N-01C.4** Publier les traductions vérifiées et consigner les pages encore françaises.


### I18N-01D — Guide de rédaction anglais

- [x] **I18N-01D.1** Traduire le guide complet et distinguer les règles françaises de leur adaptation anglaise.
- [x] **I18N-01D.2** Conserver les références, l’exemple illustré et les limites ; relier les deux versions.
- [x] **I18N-01D.3** Contrôler les liens, les commandes et le suivi ; publier le résultat relu.

Cette étape traduit la politique du projet. Elle ne certifie pas les pages publiées ni le niveau de lecture du public.


### CODE-01D — Contrôleur des sources et noms de fichiers

- [x] **CODE-01D.1** Vérifier le traitement des chemins accentués, des fichiers suivis et des mentions DCO.
- [x] **CODE-01D.2** Lire les chemins Git sans échappement et ajouter les explications françaises–anglaises.
- [x] **CODE-01D.3** Reproduire le cas accentué dans un dépôt temporaire ; contrôler les sources réelles et les commits.
- [x] **CODE-01D.4** Documenter le résultat, exécuter les tests utiles et publier le lot.

Les données de l’appareil et les dimensions ne changent pas. Un nouvel essai graphique FlightGear n’est pas requis pour ce contrôleur.

CODE-01D : 112 tests locaux réussis ; contrôles des sources, du formatage et des traductions réussis.


### I18N-01E — Roulage en pente dans les deux langues

- [x] **I18N-01E.1** Traduire l’atelier34 et le rapport du lot55 en conservant les mesures et leurs limites.
- [x] **I18N-01E.2** Relire les images natives et la référence A12 ; conserver la commande exécutable sans modification.
- [x] **I18N-01E.3** Relier les versions et leurs preuves ; vérifier les liens et les empreintes avant publication.

Les essais du lot55 restent historiques. La traduction ne constitue pas une nouvelle validation de l’appareil actuel.


### CODE-01E / I18N-01F — Fabrication du paquet et notices installées

- [x] **CODE-01E.1** Relire la fabrication du paquet, les aperçus, les fichiers ajoutés et le manifeste.
- [x] **CODE-01E.2** Commenter les décisions en français et en anglais ; conserver le refus d’écrasement.
- [x] **I18N-01F.1** Fournir une notice anglaise complète et des liens entre les deux langues dans le paquet.
- [x] **I18N-01F.2** Inclure la notice anglaise dans le manifeste et la protection contre l’écrasement.
- [x] **CODE-01E.3** Vérifier un paquet neuf, ses deux notices et les contrôles existants ; documenter puis publier.

Le paquet reste une préparation alpha.4. Aucune nouvelle publication de version n’est prévue.


### I18N-01G — Aide et messages du lanceur

- [x] **I18N-01G.1** Relever les messages propres au lanceur et les distinguer des erreurs de Python ou du système.
- [x] **I18N-01G.2** Afficher les textes français et anglais côte à côte ; conserver les options et les chemins.
- [x] **I18N-01G.3** Vérifier l’aide, le contrôle sans lancement et une erreur ; mettre à jour les notices et le bilan.

Les messages produits par FlightGear, Python et le système ne sont pas traduits par ce lot.


### CODE-01F — Reconstruction du tutoriel

- [x] **CODE-01F.1** Examiner l’ordre des fragments, les chemins de sortie et la comparaison des recettes.
- [x] **CODE-01F.2** Refuser les chemins qui sortent du dossier d’exercice avant toute écriture ; commenter les garanties et limites en français–anglais.
- [x] **CODE-01F.3** Tester les chemins invalides, un dossier déjà présent et une reconstruction simple.
- [x] **CODE-01F.4** Reconstruire le vrai tutoriel, documenter les résultats et publier le lot vérifié.

Les blocs Python restent du code de projet exécuté volontairement. Le contrôle des chemins ne transforme pas ces recettes en code isolé.


### I18N-01H — Conduite et responsables

- [x] **I18N-01H.1** Traduire CODE_OF_CONDUCT et MAINTAINERS sans modifier les règles ou les responsabilités.
- [x] **I18N-01H.2** Relier les pages et le parcours anglais ; conserver l’absence de canal confidentiel dédié.
- [x] **I18N-01H.3** Vérifier les liens et les traductions suivies, puis publier.


### I18N-01I — Architecture actuelle et repères

- [x] **I18N-01I.1** Relire le chargement, les scripts et les unités dans les sources actuelles.
- [x] **I18N-01I.2** Actualiser la page française et rédiger son équivalent anglais ; distinguer géométrie, paramètres de vol et cotes du manuel.
- [x] **I18N-01I.3** Ajouter un schéma de fonctionnement, les liens de preuve et le suivi de traduction ; vérifier puis publier.

Cette étape explique l’existant. Elle ne modifie pas les dimensions ni les coefficients aérodynamiques.

Bilan de la reprise : [travaux, commits et preuves du 2 décembre](docs/developpement/session-2026-12-02.md).


### I18N-01J — Sommaire du tutoriel

- [x] **I18N-01J.1** Réparer les lignes séparées du tableau français et signaler les anciens nombres comme historiques.
- [x] **I18N-01J.2** Traduire tout le sommaire, ses préparatifs et ses liens ; identifier les chapitres encore français.
- [x] **I18N-01J.3** Conserver les commandes, vérifier les liens et le suivi, puis publier.


### Point d’arrêt — quota demandé

Le 2 décembre 2026, le compteur indique 25 % utilisés, soit 75 % restants.
Arrêt des nouveaux travaux à ce seuil ; douze traductions suivies et 117 tests locaux réussis.
Les séances FlightGear créées sont fermées ; aucun processus `fgfs` ne reste au contrôle.

Reprise proposée : traduire le relevé dimensionnel A2/A12, poursuivre les autres ateliers et la révision des modules encore marqués « À réviser ».
La silhouette de verrière reste à faire accepter. La version alpha.4 reste non publiée.


### Priorité du 3 décembre 2026 — fidélité initiale et comparaison au manuel

La fidélité du planeur reprend la priorité. La traduction générale passe au second plan ; les nouvelles explications restent bilingues.
Seuil demandé pour cette reprise : arrêter les nouveaux travaux à 50 % de quota restant. Compteur initial : 100 % restants.

### VIS-57 — Superposer le modèle au plan du manuel

- [x] **VIS-57.1** Identifier la page et la vue du manuel ; vérifier les cotes utilisables et les limites du dessin numérisé.
- [x] **VIS-57.2** Projeter le maillage FlightGear sans perspective ; consigner les repères, l’échelle uniforme et les transformations.
- [x] **VIS-57.3** Produire la superposition et un détail de la verrière ; montrer aussi les vues séparées pour distinguer les contours.
- [x] **VIS-57.4** Vérifier la reproductibilité et les alignements ; identifier les écarts sans présenter le dessin comme un relevé exact.
- [x] **VIS-57.5** Documenter la méthode avec images FR/EN, publier les outils et les preuves ; utiliser les écarts pour prioriser les corrections.

Une projection du maillage n’est pas une capture native. Les proportions du scan et la vue schématique doivent être contrôlées avant de déduire des dimensions.
Ne pas déformer séparément la largeur et la hauteur pour forcer un accord.

#### Précision sur le choix du plan / Drawing selection

Privilégier le grand plan coté demandé par le mainteneur. Garder les schémas A1 et A12 comme comparaisons complémentaires.
Le dessin C1, page PDF 52, montre le fuselage 33001-200 et ses stations longitudinales.
C’est un candidat à confirmer : il décrit la structure tubulaire, pas le contour extérieur complet ni la verrière.
Vérifier aussi son domaine d’application avant de transférer ses cotes au modèle.

Prefer the large dimensioned drawing requested by the maintainer. Keep A1 and A12 as supplementary comparisons.
Drawing C1, PDF page 52, shows fuselage assembly 33001-200 and its longitudinal stations.
This candidate remains to be confirmed: it describes the tubular structure, not the complete outer skin or canopy.
Check its aircraft applicability before transferring dimensions to the model.

#### Référence confirmée / Confirmed reference

Le mainteneur confirme A12 (page PDF 20) comme premier comparatif.
Caler la projection sur les centres des roues, avec une seule échelle et une rotation.
Consigner l’incertitude du pointage et l’assiette obtenue. Les hauteurs dessinées ne sont pas des cotes certifiées.
C1 reste une référence complémentaire pour les stations de structure.

The maintainer confirms A12 (PDF page 20) for the first comparison.
Align the projection with both wheel centres using one uniform scale and one rotation.
Record picking uncertainty and the resulting attitude. Drawn heights are not certified dimensions.
C1 remains a supplementary source for structural stations.

VIS-57 livré : atelier36 FR/EN, superposition A12, capture native 2024.1.7, 120 tests locaux réussis. Les corrections de forme restent à réaliser.
VIS-57 delivered: FR/EN workshop36, A12 overlay, native 2024.1.7 capture, 120 passing local tests. Shape corrections remain pending.

### VIS-58 — Corriger le profil confirmé / Correct the confirmed profile

Référence visuelle confirmée : A12 ; recouper les détails avec les photos et H20–H22 pour le patin.
Confirmed visual reference: A12; cross-check details against photographs and H20–H22 for the skid.

- [x] **VIS-58.1** Relever les contours et les deux stations des pilotes ; conserver longueur, envergure et distances du train cotées. / Trace contours and both pilot stations; retain dimensioned length, span and wheel spacing.
- [x] **VIS-58.2** Reprendre le nez, le seuil et le raccord arrière ; conserver les raccords fermés. / Revise nose, sill and rear fairing; preserve closed joins.
- [x] **VIS-58.3** Remplacer le patin droit par une semelle courbe avec appuis ; contrôler dimensions, position et contacts. / Replace the straight skid with a curved shoe and supports; check dimensions, position and contacts.
- [ ] **VIS-58.4** Revoir la verrière, son ouverture et la dérive ; vérifier les occupants avec les repères CG et les photos. / Review canopy, opening and fin; check occupants against CG references and photographs.
- [ ] **VIS-58.5** Comparer avant/après, vérifier dans FlightGear, fermer les séances, documenter FR/EN et publier chaque étape. / Compare before/after, verify in FlightGear, close sessions, document FR/EN and publish each stage.

Les dimensions tirées des pixels restent des estimations ; signaler les écarts avec les cotes écrites plutôt que de les masquer.
Pixel-derived dimensions remain estimates; report discrepancies against written dimensions rather than hiding them.

### DOC-59 — Clarifier la page d’accueil / Clarify the project home page

Priorité secondaire après les corrections du modèle. / Secondary priority after model corrections.

- [x] **DOC-59.1** Relire le guide de rédaction et vérifier l’état annoncé. / Review the writing guide and verify reported status.
- [x] **DOC-59.2** Structurer le README français : but, état, démarrage, preuves, contribution. / Structure the French README: purpose, status, getting started, evidence, contribution.
- [x] **DOC-59.3** Aligner la version anglaise et vérifier les liens et la traduction. / Align the English version and check links and translation.
- [x] **DOC-59.4** Relire, consigner les limites, committer et publier. / Review, record limitations, commit and publish.

DOC-59 : accueil FR/EN restructuré ; liens locaux et commandes contrôlés. Audit web et essai avec un débutant non réalisés.
DOC-59: FR/EN home pages restructured; local links and commands checked. Web audit and beginner trial not performed.

VIS-58 partiel : nez, seuil et patin corrigés ; atelier37 FR/EN, 122 tests locaux et 14 assertions natives réussis. Roulage cas2 vérifié. Raccord arrière, dérive et audit des stations des masses restent ouverts.
Partial VIS-58: nose, sill and skid corrected; FR/EN workshop37, 122 local tests and 14 native assertions passed. Case2 rolling checked. Rear fairing, fin and mass-station audit remain open.

#### VIS-58 suite — Raccord arrière et dérive / Rear fairing and fin

- [x] **VIS-58.6** Examiner les pages de réglage, relever les angles cotés et distinguer dessin et mesures. / Review rigging pages, record dimensioned angles and distinguish sketches from measurements.
- [x] **VIS-58.7** Corriger le profil arrière avec des jonctions continues ; contrôler la dérive et conserver les dimensions confirmées. / Correct the rear profile with continuous joins; check the fin and retain confirmed dimensions.
- [x] **VIS-58.8** Régénérer la comparaison, vérifier les ouvertures et les occupants, documenter FR/EN et publier la nouvelle étape. / Regenerate the comparison, check openings and occupants, document FR/EN and publish the next stage.

### DOC-60 — Appliquer les règles à toute la documentation / Apply the rules across documentation

Référence complémentaire : GNU Rebuild The Sky, guide de rédaction consulté le 3 décembre 2026.
Additional reference: GNU Rebuild The Sky writing guide, consulted on 3 December 2026.

- [x] **DOC-60.1** Étendre le guide FR/EN : portée complète, WCAG AA et lecture 3.1.5 AAA, anglais STE, Diátaxis et limites ISO. / Extend the FR/EN guide: full scope, WCAG AA and 3.1.5 AAA reading support, STE English, Diátaxis and ISO limits.
- [x] **DOC-60.2** Inventorier les manuels, README, guides, versions, formulaires, erreurs et aides ; distinguer révision et validation humaine. / Inventory manuals, READMEs, guides, releases, forms, errors and help; distinguish editorial review from human validation.
- [x] **DOC-60.3** Réviser les accès prioritaires FR/EN et les formulaires GitHub ; préserver les commandes, preuves et licences. / Revise priority FR/EN entry points and GitHub forms; preserve commands, evidence and licences.
- [ ] **DOC-60.4** Poursuivre les révisions par lots ; vérifier liens, libellés, traductions et parcours, puis publier les preuves disponibles. / Continue batch reviews; check links, labels, translations and workflows, then publish available evidence.
- [ ] **DOC-60.5** Faire vérifier le clavier, le contraste, l’écran étroit et une activité par un débutant ; consigner les résultats réels. / Check keyboard access, contrast, narrow screens and a beginner activity; record actual results.

L’objectif du tutoriel reste 10 ans. Aucun audit global WCAG, STE ou ISO n’est déclaré accompli.
The tutorial target remains age 10. No complete WCAG, STE or ISO audit is claimed.

DOC-60.1–.2 : guide FR/EN étendu, suivi et inventaire de candidats actualisés. Sources et traductions contrôlées ; audit publié et essai débutant non réalisés.
DOC-60.1–.2: FR/EN guide extended, tracker and candidate inventory updated. Sources and translations checked; published-page audit and beginner trial not performed.

DOC-60.3 : accès manuel FR/EN et dépannage ajoutés ; README et trois formulaires GitHub relus. Contrôles sources, traductions et liens locaux réussis. Rendu des formulaires et essai clavier non réalisés.
DOC-60.3: FR/EN manual entry points and troubleshooting added; READMEs and three GitHub forms reviewed. Source, translation and local-link checks passed. Form rendering and keyboard trial not performed.

DOC-60.4, premier passage : INSTALL FR/EN révisés, commandes conservées et libellés comparés aux sources. Relecture des liens et traductions réussie ; aucun nouvel essai de lancement ni essai débutant. Les autres supports restent à réviser.
DOC-60.4, first pass: INSTALL FR/EN revised, commands preserved and labels compared with sources. Link and translation review passed; no new launch test or beginner trial. Other content remains to be reviewed.

### DOC-61 — Introduire le manuel DITA 1.3 / Introduce the DITA 1.3 manual

Conserver les pages Markdown existantes. Diátaxis organise les besoins ; DITA fournit des types de sujets XML et des cartes de publication.
Retain existing Markdown pages. Diátaxis organizes needs; DITA supplies XML topic types and publication maps.

- [x] **DOC-61.1** Consulter la spécification officielle OASIS DITA 1.3 et les grammaires ; consigner édition, provenance et empreintes. / Consult the official OASIS DITA 1.3 specification and grammars; record edition, provenance and fingerprints.
- [x] **DOC-61.2** Créer des cartes FR/EN et les premiers sujets concept, tâche et référence pour accéder au manuel et préparer un paquet. / Create FR/EN maps and initial concept, task and reference topics for manual navigation and package preparation.
- [x] **DOC-61.3** Valider les fichiers avec les DTD officielles et contrôler liens, langues et commandes ; distinguer validation XML et qualité éditoriale. / Validate files against official DTDs and check links, languages and commands; distinguish XML validation from editorial quality.
- [x] **DOC-61.4** Documenter la reconstruction, les limites et la migration progressive ; actualiser le guide, les accès et l’inventaire. / Document reproduction, limitations and progressive migration; update the guide, entry points and inventory.
- [ ] **DOC-61.5** Étendre ensuite les sujets sans tronquer les traductions et vérifier une publication accessible avec un lecteur. / Then extend topics without truncating translations and check an accessible publication with a reader.

Un fichier Markdown ne devient pas conforme DITA par sa seule organisation. Les audits d’accessibilité et de compréhension restent distincts.
A Markdown file does not become DITA-conformant through organization alone. Accessibility and comprehension audits remain separate.

DOC-61.1–4 : dix fichiers XML, cinq paires FR/EN acceptées par les DTD officielles intactes. Deux cas invalides sont refusés. La conversion complète, la publication et les essais lecteurs restent ouverts.
DOC-61.1–4: ten XML files, five FR/EN pairs accepted by unchanged official DTDs. Two invalid cases are rejected. Complete conversion, publication and reader trials remain open.

VIS-58.6–8 : candidat alpha.6 et atelier38 FR/EN vérifiés ; angle visuel estimé, incidence constructeur non confirmée. Acceptation visuelle et audit des masses restent ouverts.
VIS-58.6–8: alpha.6 candidate and FR/EN workshop38 checked; estimated visual angle, manufacturer incidence unconfirmed. Visual acceptance and mass audit remain open.

### VIS-62 — Reprendre le nez et la courbe de verrière / Revise nose and canopy curve

Priorité confirmée par le mainteneur : le nez et la verrière restent incorrects. Ne pas clôturer leur acceptation visuelle.
Maintainer priority: nose and canopy remain incorrect. Do not close visual acceptance.

- [x] **VIS-62.1** Relever le contour A12 au calage inchangé ; comparer les photos et distinguer silhouette et cotes. / Trace A12 with unchanged alignment; compare photographs and distinguish outline from dimensions.
- [x] **VIS-62.2** Corriger ensemble le nez, le raccord transparent et la courbe de verrière ; conserver une jonction fermée. / Correct nose, glazing junction and canopy curve together; preserve a closed join.
- [x] **VIS-62.3** Vérifier les cadres, les occupants et toute la course d’ouverture dans FlightGear ; fermer les séances. / Check frames, occupants and full opening travel in FlightGear; close sessions.
- [x] **VIS-62.4** Publier une comparaison avant/après, les limites et le tutoriel FR/EN ; versionner et commiter. / Publish before/after comparison, limitations and FR/EN tutorial; version and commit.

VIS-62 : candidat alpha.7, coque fermée et poignée distincte ; 122 tests et 14 contrôles natifs réussis. Forme finale et dimensions de poignée à valider.
VIS-62: alpha.7 candidate, closed shell and separate handle; 122 tests and 14 native checks passed. Final shape and handle dimensions remain subject to validation.

### VIS-63 — Trois retouches annotées / Three annotated corrections

- [x] **VIS-63.1** Relever les contours supérieur et inférieur du nez ainsi que le raccord verrière–aile sur A12. / Trace upper and lower nose contours and the canopy–wing join on A12.
- [x] **VIS-63.2** Corriger localement les trois écarts ; garder les roues et le calage inchangés. / Correct the three local differences; retain wheel positions and alignment.
- [x] **VIS-63.3** Vérifier le maillage et l’ouverture dans FlightGear ; fermer la séance et documenter FR/EN avec images. / Check mesh and opening in FlightGear; close the session and document FR/EN with images.
- [x] **VIS-63.4** Versionner, commiter et publier le candidat sans déclarer une acceptation visuelle acquise. / Version, commit and publish the candidate without claiming visual acceptance.

### DOC-64 — Publier le premier manuel PDF / Publish the initial PDF manual

Le PDF couvre les premiers sujets DITA. Les ateliers restent accessibles par liens ; leur conversion complète reste ouverte.
The PDF covers the initial DITA topics. Workshops remain available through links; their complete conversion remains open.

- [x] **DOC-64.1** Relever les outils TeX disponibles et choisir une chaîne sans installation inutile. / Inspect available TeX tools and choose a build without unnecessary installation.
- [x] **DOC-64.2** Générer des sources LaTeX FR/EN depuis les cartes DITA, avec navigation, liens et périmètre explicite. / Generate FR/EN LaTeX sources from DITA maps, with navigation, links and explicit scope.
- [x] **DOC-64.3** Compiler les PDF et vérifier chaque page, les commandes, les liens et les caractères. / Compile PDFs and check every page, commands, links and characters.
- [x] **DOC-64.4** Livrer PDF, sources et recette reproductible ; documenter les limites d’accessibilité sans conformité non vérifiée. / Deliver PDFs, sources and a reproducible build; document accessibility limits without unverified compliance claims.

La validation DITA ne certifie pas le PDF. Un audit PDF/UA et des essais lecteurs restent distincts.
DITA validation does not certify the PDF. A PDF/UA audit and reader trials remain separate.

- [x] **VIS-63.5** Intégrer les trois nouvelles annotations : jonction derrière le patin et deux portions du ventre ; conserver train et semelle. / Apply the three new annotations: junction behind the skid and two belly sections; retain gear and shoe.

VIS-63 : candidat alpha.8 vérifié, atelier40 FR/EN ; 122 tests et 14 contrôles natifs réussis. Six zones retouchées, acceptation visuelle encore ouverte.
VIS-63: alpha.8 candidate checked, FR/EN workshop40; 122 tests and 14 native checks passed. Six adjusted areas, visual acceptance still open.

DOC-64 : PDF FR/EN de cinq pages produits depuis les quatre sujets DITA avec XeLaTeX existant. Pages, texte extrait et liens vérifiés. Les ateliers restent liés ; PDF non balisés et audit d’accessibilité non réalisé.
DOC-64: five-page FR/EN PDFs produced from four DITA topics with existing XeLaTeX. Pages, extracted text and links checked. Workshops remain linked; PDFs are untagged and accessibility was not audited.

### VIS-65 — Gouvernail de direction distinct / Separate rudder

- [x] **VIS-65.1** Examiner G1 et A2 du manuel ; distinguer contour estimé, axe de maquette et débattement publié. / Review manual G1 and A2; distinguish estimated outline, model hinge axis and published travel.
- [x] **VIS-65.2** Séparer dérive et gouvernail avec partie supérieure avancée ; conserver le contour au neutre. / Separate fin and rudder with an upper balance horn; preserve the neutral outline.
- [x] **VIS-65.3** Relier la rotation visuelle à la position effective de direction ; synchroniser peinture et grille. / Link visual rotation to effective rudder position; synchronize paint and grid.
- [x] **VIS-65.4** Vérifier la conservation des surfaces, le sens de rotation et les trois positions dans FlightGear. / Check surface preservation, rotation direction and three positions in FlightGear.
- [x] **VIS-65.5** Documenter FR/EN avec images, versionner, fermer la séance et publier. / Document FR/EN with images, version, close the session and publish.

Portée : les coefficients et butées du modèle de vol restent inchangés dans cette étape visuelle. La différence avec les 30 degrés publiés reste explicite.
Scope: flight-model coefficients and stops remain unchanged in this visual stage. The difference from the published 30 degrees stays explicit.

### VIS-66 — Comparaisons complémentaires / Additional comparison views

Demande du mainteneur : appliquer le même exercice aux vues de dessus, de dessous et de face.
Maintainer request: apply the same comparison exercise to top, bottom and front views.

- [x] **VIS-66.1** Inventorier les dessins du manuel pour chaque vue ; relever page, échelle, cotes et pièces visibles. Signaler les vues absentes. / Inventory manual drawings for each view; record page, scale, dimensions and visible parts. Identify missing views.
- [x] **VIS-66.2** Définir les repères de calage indépendants et leur incertitude ; employer une échelle uniforme sans déformation du dessin. / Define independent alignment anchors and uncertainty; use uniform scale without deforming the drawing.
- [ ] **VIS-66.3** Produire les superpositions dessus, dessous et face à partir des projections orthographiques du maillage. / Produce top, bottom and front overlays from orthographic mesh projections.
- [ ] **VIS-66.4** Vérifier largeurs, ailes, empennages, haubans et train ; distinguer contour, épaisseur et éléments cachés. / Check widths, wings, tail, struts and gear; distinguish outline, thickness and hidden parts.
- [ ] **VIS-66.5** Corriger par étapes, comparer dans FlightGear et documenter FR/EN avec images et limites ; versionner et commiter. / Correct in stages, compare in FlightGear and document FR/EN with images and limitations; version and commit.

### DOC-66 — Lire le README en deux niveaux / Read the README in two layers

- [x] **DOC-66.1** Placer mission, périmètre, gratuité, licence et aperçu en tête ; viser une compréhension en moins de 30 secondes. / Put mission, scope, free access, licence and preview first; target understanding within 30 seconds.
- [x] **DOC-66.2** Séparer fonctions présentes, travaux prévus, prérequis connus et limites ; distinguer candidat vérifié et travail en cours. / Separate available features, planned work, known requirements and limits; distinguish checked candidate from ongoing work.
- [x] **DOC-66.3** Donner un démarrage copiable, puis les guides détaillés et canaux existants ; conserver les preuves historiques. / Provide a copyable start, then detailed guides and existing channels; retain historical evidence.
- [x] **DOC-66.4** Vérifier les commandes, liens, repères et traductions FR/EN ; consigner les limites de la relecture. / Check commands, links, anchors and FR/EN translations; record review limits.

La lecture en 30 secondes est un objectif de présentation, pas un résultat chronométré avec un lecteur.
The 30-second reading target is a presentation goal, not a timed reader-test result.

DOC-66 : README FR/EN réorganisés ; licence et aperçu en tête, états et prérequis distingués. Commandes conservées, liens locaux et ancres vérifiés. Lecture chronométrée et audit du rendu publié non réalisés.
DOC-66: FR/EN READMEs reorganized; licence and preview first, states and requirements separated. Commands preserved, local links and anchors checked. Timed reading and published-render audit not performed.

### PUB-67 — Mettre à jour main / Update main

- [x] Corriger la mise en forme du test de roue d’aile. / Fix wing-tip test formatting.
- [x] Vérifier les contrôles GitHub sur les deux versions Python. / Check GitHub validation on both Python versions.
- [x] Intégrer la proposition dans main et vérifier le commit distant. / Merge the proposal into main and verify the remote commit.

Publication vérifiée : proposition 2 intégrée, commit principal `4fb4233`. / Verified publication: proposal 2 merged, main commit `4fb4233`.

VIS-65 : neuf positions imposées dans FlightGear ; séance fermée. Axe estimé et butée constructeur restent à valider.
VIS-65: nine forced positions in FlightGear; session closed. Estimated hinge and manufacturer travel still need validation.

### VIS-66A — Caler les vues A1 / Align the A1 views

- [x] Archiver la planche A1 (page PDF 10) et ses repères mesurés ; séparer les deux échelles. / Archive A1 (PDF page 10) and measured anchors; separate the two scales.
- [x] Caler chaque vue sur les extrémités des ailes, avec une transformation uniforme. / Align each view with wing-tip anchors using a uniform transform.
- [x] Produire dessus et face superposés ; fournir le dessous du modèle sans inventer un dessin constructeur. / Overlay top and front views; provide model underside without inventing a manufacturer drawing.
- [x] Mesurer les écarts restants, documenter FR/EN et conserver les limites du scan. / Measure remaining differences, document FR/EN and retain scan limitations.

La géométrie alpha.9 reste inchangée pendant ce diagnostic. / Alpha.9 geometry remains unchanged during this diagnostic.

### CI-68 — Contrôler les commits de chaque envoi / Check each push's commits

- [x] Limiter le contrôle DCO aux commits de l’envoi, comme pour une proposition. / Scope DCO checks to the pushed commits, as for a pull request.
- [x] Conserver la vérification stricte des signatures et signer les futures fusions. / Retain strict sign-off validation and sign future merges.
- [x] Vérifier GitHub avant l’intégration suivante. / Verify GitHub before the next merge.

Le commit de fusion GitHub a38d671 n’a pas de mention DCO. Aucun historique publié ne sera réécrit. / GitHub merge a38d671 has no DCO trailer. Published history will not be rewritten.

VIS-66A terminé : dessus exploitable comme repère de forme ; face corrigée après identification de l’aile tronquée ; dessous constructeur absent. Ateliers 42 FR/EN et trois vues natives.
VIS-66A complete: top usable as a shape reference; front corrected after identifying the truncated wing; manufacturer underside absent. FR/EN workshop 42 and three native views.

### VIS-69 — Arrondir l’empennage horizontal / Round the horizontal tail

- [x] Conserver les 93 pouces d’envergure A2 et ajuster les surfaces projetées aux 11,28 et 9,23 pieds carrés publiés. / Retain A2's 93-inch span and match projected areas to the published 11.28 and 9.23 square feet.
- [x] Construire des bouts arrondis estimés et recalculer la charnière géométrique ; synchroniser son animation. / Build estimated rounded tips and recalculate the geometric hinge; synchronize its animation.
- [x] Vérifier symétrie, surfaces, continuité et mouvement ; comparer A1 et FlightGear. / Check symmetry, areas, continuity and motion; compare A1 and FlightGear.
- [x] Documenter FR/EN, intégrer l’étape alpha.10 (distribuée dans alpha.12) et fermer FlightGear. / Document FR/EN, integrate alpha.10 (distributed in alpha.12) and close FlightGear.

Les cotes de surface ne définissent pas un contour unique. L’arrondi, la hauteur et la position longitudinale restent estimés. Coefficients de vol inchangés. / Area dimensions do not define a unique outline. Curvature, height and longitudinal placement remain estimates. Flight coefficients unchanged.

### DOC-70 — Publier le manuel depuis DITA / Publish the manual from DITA

- [x] **DOC-70.1** Inventorier sources et outils ; comparer le contenu LaTeX et DITA. / Inventory sources and tools; compare LaTeX and DITA content.
- [x] **DOC-70.2** Compléter les cartes FR/EN ; documenter DITA-OT et FOP. / Complete FR/EN maps; document DITA-OT and FOP.
- [x] **DOC-70.3** Fournir une commande unique DITA vers PDF2/FOP, HTML5 hors ligne, man et GNU Info. / Provide one DITA command for PDF2/FOP, offline HTML5, man and GNU Info.
- [x] **DOC-70.4** Vérifier XML, grammaire officielle DITA 1.3, contenu et génération complète dans un dossier neuf. / Check XML, official DITA 1.3 grammar, content and complete generation in a fresh folder.
- [x] **DOC-70.5** Ouvrir chaque format dans un lecteur adapté ; vérifier accents, images, navigation et liens. / Open each format with a suitable reader; check accents, images, navigation and links.
- [x] **DOC-70.6** Retirer LaTeX du manuel après validation du nouveau PDF ; actualiser contribution, guides et preuves FR/EN. / Remove LaTeX from the manual after verifying the new PDF; update FR/EN contribution, guides and evidence.

Conserver les autres usages éventuels de LaTeX. Documenter toute vérification impossible ; ne pas annoncer une génération complète si un format échoue. / Preserve any other LaTeX uses. Document unavailable checks; do not report a complete build when a format fails.

### VIS-66B — Reconnaître l’aile tronquée / Recognize the truncated wing

- [x] Retirer le calage de face utilisant la coupure comme extrémité. / Remove front alignment that treats the cut as a wing tip.
- [x] Caler sur l’axe du fuselage et la demi-aile complète à droite du dessin ; garder une échelle uniforme. / Align on the fuselage axis and complete right-hand half-wing; retain uniform scale.
- [x] Régénérer les images et corriger les conclusions FR/EN. / Regenerate images and correct FR/EN conclusions.

Correction du mainteneur : A1 présente une aile tronquée. L’ancien diagnostic de fuselage décentré était erroné. / Maintainer correction: A1 shows a truncated wing. The previous off-center fuselage diagnosis was incorrect.

### VIS-71 — Retouches de dessus et aérofreins / Top-view corrections and dive brakes

- [x] Ajouter les aérofreins et ailerons à la comparaison A1 ; distinguer pièce absente du modèle et pièce omise du dessin comparatif. / Add dive brakes and ailerons to A1 comparisons; distinguish absent model parts from omitted overlay groups.
- [x] Vérifier emplacement, surfaces et débattements des aérofreins avec le manuel, dessus et dessous, rentrés et sortis. / Check dive-brake placement, areas and travel against the manual, above and below, retracted and deployed.
- [x] Reprendre les contours d’ailes et les raccords du fuselage entourés ; conserver les cotes explicites et vérifier les autres vues. / Revise marked wing outlines and fuselage fairings; retain explicit dimensions and check other views.
- [x] Vérifier largeur de verrière et placement d’empennage sans déformer le scan ; distinguer calage et géométrie. / Check canopy width and tail placement without distorting the scan; distinguish alignment from geometry.
- [x] Documenter FR/EN les mesures, corrections et limites ; tester dans FlightGear, fermer la séance, versionner et publier. / Document FR/EN measurements, changes and limits; test in FlightGear, close the session, version and publish.

VIS-71 diagnostic : les deux panneaux supérieurs sont désormais visibles en violet dans la comparaison.
Les panneaux inférieurs et les ailerons séparés sont absents du maillage alpha.10.
J1 (PDF 236) et J38 (PDF 273) archivés ; cotes relevées dans [l’atelier 44](docs/construction/44-aerofreins.md).
La correction géométrique et ses essais FlightGear restent ouverts.

VIS-71 diagnostic: both upper panels now appear in purple in the comparison.
Lower panels and separate ailerons are absent from the alpha.10 mesh.
J1 (PDF 236) and J38 (PDF 273) archived; dimensions recorded in [workshop 44](docs/en/construction/44-aerofreins.md).
Geometry correction and its FlightGear tests remain open.

### VIS-71B — Construire les quatre aérofreins / Build the four dive brakes

- [x] Replacer les panneaux supérieurs aux stations J1 ; adapter leur hauteur au profil existant. / Move upper panels to J1 stations; fit their height to the existing profile.
- [x] Ajouter les deux panneaux inférieurs ; conserver leurs charnières arrière distinctes. / Add both lower panels; retain their separate aft hinges.
- [x] Synchroniser peinture, grille et animations avec les courses A2 de 85° et 75°. / Synchronize paint, grid and animations with A2 travel of 85° and 75°.
- [x] Vérifier dimensions, symétrie et axe ; observer positions fermées et ouvertes dans FlightGear. / Check dimensions, symmetry and hinge; inspect closed and open states in FlightGear.
- [x] Intégrer l’étape alpha.11 (distribuée dans alpha.12) avec tutoriel FR/EN, images et limites ; fermer la séance. / Integrate alpha.11 (distributed in alpha.12) with FR/EN tutorial, images and limits; close the session.

La correction du vrillage et du profil général de l’aile suivra séparément. Les coefficients de vol ne changent pas dans ce lot.
Wing twist and overall profile correction will follow separately. Flight coefficients do not change in this stage.

DOC-70 terminé : quatre formats FR/EN produits sans LaTeX. Seize XML validés avec les DTD officielles ; PDF illustrés de huit pages.
HTML hors ligne, navigation clavier et écran étroit contrôlés ; six pages man rendues ; menus et renvois Info essayés dans Emacs.
Le manuel couvre sept sujets par langue. La conversion complète des ateliers et les audits globaux restent ouverts.
DOC-70 complete: four FR/EN formats built without LaTeX. Sixteen XML files validated with official DTDs; eight-page illustrated PDFs.
Offline HTML, keyboard navigation and narrow screens checked; six man pages rendered; Info menus and cross-references tested in Emacs.
The manual covers seven topics per language. Full workshop conversion and global audits remain open.

VIS-71B : alpha.11 vérifiée, 136 tests réussis ; panneaux supérieurs et inférieurs observés dans FlightGear, séances fermées.
VIS-71B: alpha.11 checked, 136 tests passed; upper and lower panels inspected in FlightGear, sessions closed.

### VIS-72 — Reprendre le contour coté des ailes / Restore the dimensioned wing outline

- [x] Placer le changement de corde à 135,50 pouces et le bout à 306 pouces, selon J1. / Place the chord transition at 135.50 inches and the tip at 306 inches, according to J1.
- [x] Conserver la corde intérieure de 60 pouces ; appliquer 30 pouces au bout et le recul de 9 pouces du bord avant. / Retain the 60-inch inner chord; apply 30 inches at the tip and a 9-inch leading-edge setback.
- [x] Supprimer la section intermédiaire estimée qui dévie du segment droit ; vérifier surface, miroir et attaches des roues. / Remove the estimated intermediate section that departs from the straight segment; check area, symmetry and wheel attachments.
- [x] Comparer A1 et FlightGear, documenter FR/EN, versionner alpha.12, commiter et publier. / Compare A1 and FlightGear, document FR/EN, version alpha.12, commit and publish.

Ce lot traite le contour en plan. Incidence, vrillage, dièdre et profil NACA restent une étape distincte avec contrôle du repère.
This stage addresses the planform. Incidence, twist, dihedral and the NACA section remain a separate stage requiring reference-frame checks.

### VIS-73 — Vérifier les angles et les repères / Check wing angles and reference frames

- [x] Relever les incidences, le vrillage et le dièdre de J1 avec leurs stations. / Record J1 incidence, twist and dihedral with their stations.
- [x] Mesurer les angles du maillage exporté et distinguer incidence de corde et pente du longeron. / Measure exported mesh angles and distinguish chord incidence from spar slope.
- [x] Documenter les écarts FR/EN et les pièces dépendantes avant de modifier le repère. / Document differences in FR/EN and dependent parts before changing the reference frame.
- [x] Ajouter un contrôle reproductible et publier le diagnostic ; garder la correction géométrique explicitement ouverte. / Add a reproducible check and publish the diagnosis; keep the geometry correction explicitly open.

La station zéro du plan, le repère horizontal du fuselage et le profil NACA modifié demandent une justification distincte.
The drawing zero station, fuselage horizontal reference and modified NACA section need separate justification.

### PUB-74 — Distribuer alpha.12 / Distribute alpha.12

- [x] Construire le paquet depuis le commit principal vérifié, avec aperçu FlightGear. / Build the package from the verified main commit, with a FlightGear preview.
- [x] Vérifier les empreintes du manifeste et le contenu ZIP. / Check manifest fingerprints and ZIP contents.
- [x] Publier une préversion SemVer immuable avec notes FR/EN, paquet et manuels PDF. / Publish an immutable SemVer prerelease with FR/EN notes, package and PDF manuals.

### VIS-75 — Ajouter le vrillage relatif / Add relative wing twist

- [x] Appliquer la variation J1 depuis la station 2 pouces, en conservant le raccord visible de racine. / Apply J1 angle variation from station 2 inches while retaining the visible root junction.
- [x] Déplacer les aérofreins et les attaches avec l’aile ; garder les roues rigides. / Move dive brakes and attachments with the wing; keep wheels rigid.
- [x] Mesurer le vrillage exporté, vérifier les charnières et les cotes, puis comparer dans FlightGear. / Measure exported twist, check hinges and dimensions, then compare in FlightGear.
- [x] Documenter les limites FR/EN, versionner alpha.13, commiter et publier après contrôles. / Document limits in FR/EN, version alpha.13, commit and publish after checks.

L’incidence absolue, le dièdre et le profil NACA restent ouverts. Le raccord central actuel reste une contrainte de maquette.
Absolute incidence, dihedral and the NACA section remain open. The current central junction remains a model constraint.

### VIS-76 — Conserver les gouvernes bleues / Preserve blue control surfaces

- [x] Corriger la peinture qui recouvre actuellement les gouvernes de profondeur en jaune. / Correct paint that currently covers elevator surfaces in yellow.
- [x] Séparer les textures des parties fixes et mobiles, sans modifier les dimensions ou charnières. / Separate fixed and moving textures without changing dimensions or hinges.
- [x] Vérifier dessus, dessous et débattement dans FlightGear ; documenter FR/EN et versionner alpha.14. / Check top, bottom and travel in FlightGear; document FR/EN and version alpha.14.

État de publication au 3 décembre 2026 : alpha.12, alpha.13 et alpha.14 sont intégrées et téléchargeables. Alpha.14 passe 139 tests locaux et les quatre contrôles GitHub.
Publication status on 3 December 2026: alpha.12, alpha.13 and alpha.14 are merged and downloadable. Alpha.14 passes 139 local tests and four GitHub checks.


### VIS-77 — Retouches de la nouvelle vue annotée / New annotated top-view corrections

Référence fournie le 3 décembre 2026 : [image annotée des quatre zones / annotated image of four areas](docs/images/lot77/retouches-annotees.png).

- [x] Revoir le placement longitudinal et le contour de l’empennage horizontal ; conserver les cotes A2 et distinguer longueur totale et bord arrière du stabilisateur. / Review horizontal-tail longitudinal placement and outline; retain A2 dimensions and distinguish overall length from stabilizer trailing edge.
- [x] Comparer les deux changements de pente du bord arrière des ailes avec A1 et J1 ; conserver la station cotée de 135,5 pouces. / Compare both wing trailing-edge transitions with A1 and J1; retain the dimensioned 135.5-inch station.
- [x] Revoir la largeur et la courbe du nez ainsi que l’avant de la verrière en vue de dessus, puis contrôler la vue de côté. / Review nose width and curve and the front canopy in top view, then check the side view.
- [x] Publier les mesures et leurs incertitudes avant correction ; documenter FR/EN, comparer dans FlightGear et fermer la séance. / Publish measurements and uncertainty before correction; document FR/EN, compare in FlightGear and close the session.

État au 16 décembre : empennage corrigé dans alpha.15, largeur du nez et raccord avant dans alpha.16. Les cassures d’ailes sont contrôlées dans VIS-77D ; leurs écarts graphiques restent documentés.
Status on 16 December: tail corrected in alpha.15, nose width and front junction in alpha.16. Wing transitions were checked in VIS-77D; graphic differences remain documented.
La géométrie reste prioritaire ; la conversion complète des ateliers en DITA reste ouverte.
Geometry remains the priority; full workshop conversion to DITA remains open.

### VIS-77A — Relever les quatre zones avant retouche / Measure four areas before refinement

- [x] Relire A1, A2 et A12 ; séparer cotes constructeur et repères graphiques. / Reread A1, A2 and A12; separate manufacturer dimensions and graphic anchors.
- [x] Relever le nez, les cassures de bord arrière et l’empennage dans le repère A1 actuel ; consigner l’incertitude. / Measure nose, trailing-edge transitions and tail in the current A1 frame; record uncertainty.
- [x] Vérifier si le placement longitudinal de l’aile explique plusieurs écarts ; éviter de déplacer chaque pièce indépendamment. / Check whether longitudinal wing placement explains multiple differences; avoid shifting each part independently.
- [x] Publier un diagnostic bilingue reproductible avant la correction géométrique. / Publish a reproducible bilingual diagnosis before geometry correction.

Reprise du 16 décembre 2026 : 85 % du quota hebdomadaire restants, seuil d’arrêt à 50 %.
Resumed on 16 December 2026: 85% weekly quota remaining, stopping threshold at 50%.

Diagnostic VIS-77A : [relevés FR](docs/construction/50-reperes-contours.md) / [EN measurements](docs/en/construction/50-reperes-contours.md). Géométrie inchangée ; correction à suivre. / Geometry unchanged; correction follows.

### VIS-77B — Vérifier puis corriger l’empennage / Check then correct the tail

- [x] Examiner G18 à G25 et les repères A12 avant de choisir la nouvelle position. / Examine G18 to G25 and A12 landmarks before choosing the new position.
- [x] Distinguer la longueur incluant la poignée et celle mesurée depuis la coque ; garder les cotes A2 explicites. / Distinguish length including the handle from length measured from the hull; retain explicit A2 dimensions.
- [x] Corriger uniquement les écarts établis ; déplacer ensemble surface, charnière et texture si nécessaire. / Correct established differences only; move surface, hinge and texture together if required.
- [x] Comparer avant/après par superposition A1 et A12, puis dans FlightGear. Fermer la séance de test. / Compare before/after with A1 and A12 overlays, then in FlightGear. Close the test session.
- [x] Exécuter les contrôles, documenter FR/EN et publier une préversion SemVer si la géométrie change. / Run checks, document in FR/EN and publish a SemVer prerelease if geometry changes.

Publication VIS-77B : [alpha.15](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.15), révision / revision `85fe839`. 140 tests, quatre contrôles GitHub et archive vérifiés. / 140 tests, four GitHub checks and archive verified.

### VIS-77C — Affiner le nez et son raccord de verrière / Refine nose and canopy junction

- [x] Comparer les largeurs A1 à cinq sections ; séparer les estimations graphiques des cotes C1/C2/C7. / Compare A1 widths at five sections; separate graphic estimates from C1/C2/C7 dimensions.
- [x] Réduire les excès de largeur établis sans déplacer la pointe, les roues ou les repères du profil A12. / Reduce established excess width without moving the tip, wheels or A12 profile landmarks.
- [x] Raccorder coque, vitrage, cadres et charnières ; contrôler l’espace intérieur et les instruments. / Join hull, glazing, frames and hinges; check interior clearance and instruments.
- [x] Superposer dessus et profil avant/après ; vérifier la verrière fermée, intermédiaire et ouverte dans FlightGear. / Overlay top and side before/after; check closed, intermediate and open canopy in FlightGear.
- [x] Fermer les séances, tester, documenter FR/EN et publier la prochaine préversion SemVer. / Close sessions, test, document in FR/EN and publish the next SemVer prerelease.

Premiers relevés : près de x = 0,94 m, A1 donne environ 0,715 m de largeur contre 0,858 m pour le maillage. À x = 0,35 m, les contours sont proches. Incertitude graphique à conserver.
Initial readings: near x = 0.94 m, A1 gives about 0.715 m width against 0.858 m for the mesh. At x = 0.35 m, outlines are close. Retain graphic uncertainty.

Résultats géométriques VIS-77C : [atelier 52 FR](docs/construction/52-largeur-nez.md) / [EN workshop 52](docs/en/construction/52-largeur-nez.md). Publication : [alpha.16](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.16), révision / revision `1429f13`. 143 tests et quatre contrôles GitHub réussis. / 143 tests and four GitHub checks passed.

### VIS-77D — Contrôler les cassures d’ailes et les aérofreins / Check wing transitions and dive brakes

- [x] Relire J1, A2 et J38 ; conserver la station 135,5 pouces et séparer cotes écrites et lecture A1. / Reread J1, A2 and J38; retain the 135.5-inch station and distinguish written dimensions from A1 readings.
- [x] Publier deux gros plans des cassures avec les repères et la marge de lecture ; expliquer tout écart non corrigé. / Publish two transition close-ups with landmarks and reading margin; explain any uncorrected difference.
- [x] Contrôler les quatre panneaux : positions, dimensions, sens d’ouverture, angles et raccords fermés sur la peau. / Check all four panels: positions, dimensions, opening direction, angles and closed skin junctions.
- [x] Capturer les positions rentrées, intermédiaires et sorties depuis le dessus et le dessous dans FlightGear ; fermer le processus. / Capture retracted, intermediate and extended positions from above and below in FlightGear; close the process.
- [x] Corriger seulement les défauts établis, puis tester et documenter FR/EN ; nouvelle version SemVer si le modèle change. / Correct established defects only, then test and document in FR/EN; use a new SemVer version if the model changes.
- [x] Séparer le bilan de ce contrôle du futur travail sur les ailerons, le dièdre et le profil NACA. / Separate this check from future aileron, dihedral and NACA section work.

Quota vérifié après alpha.16 : 80 % hebdomadaires restants ; poursuite vers le seuil demandé de 50 %.
Quota checked after alpha.16: 80% weekly remaining; continue towards the requested 50% threshold.

VIS-77D : [atelier 53 FR](docs/construction/53-peau-aerofreins.md) / [EN workshop 53](docs/en/construction/53-peau-aerofreins.md). Enfoncement corrigé par subdivision de la peau ; publication [alpha.17](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.17), révision `8559136`. / Penetration corrected by skin subdivision; alpha.17 published, revision `8559136`.

### VIS-78 — Séparer et commander les ailerons / Separate and operate the ailerons

- [x] Relire J1, A2 et les dessins d’assemblage d’ailerons ; relever stations 162 et 296 pouces, largeurs et surface totale. / Reread J1, A2 and aileron assembly drawings; record stations 162 and 296 inches, widths and total area.
- [x] Vérifier la ligne de charnière avec les largeurs 12,45 et 7,15 pouces ; distinguer fraction de corde et angle. / Check the hinge line against 12.45-inch and 7.15-inch widths; distinguish chord fraction from angle.
- [x] Préciser le joint intérieur/extérieur montré par J48 et J2, puis découper les volumes mobiles avec faces de fermeture ; conserver le contour au neutre. / Locate the inboard/outboard joint shown by J48 and J2, then cut moving volumes with closing faces; retain the neutral outline.
- [x] Relier chaque aileron à sa charnière et faire suivre livrée, grille et comparaisons orthographiques. / Connect each aileron to its hinge and retain livery, grid and orthographic comparisons.
- [x] Appliquer les courses A2 de 38° vers le haut et 18° vers le bas ; garder les sorties de simulation et l’animation cohérentes. / Apply A2 travel of 38° up and 18° down; keep simulation outputs and animation consistent.
- [x] Vérifier dimensions, surfaces, symétrie au neutre, extrémités et sens du roulis ; comparer les réponses de simulation avant/après. / Check dimensions, areas, neutral symmetry, endpoints and roll direction; compare simulated responses before/after.
- [x] Comparer au manuel par superposition et dans FlightGear : neutre, commande gauche, commande droite, dessus et dessous ; fermer les séances. / Compare with the manual through overlays and FlightGear: neutral, left command, right command, upper and lower views; close sessions.
- [x] Documenter les choix et limites FR/EN, reconstruire le tutoriel, tester puis publier une préversion SemVer après contrôles GitHub. / Document choices and limits in FR/EN, rebuild the tutorial, test, then publish a SemVer prerelease after GitHub checks.

État préalable : aucun aileron mobile dans le maillage ; sorties actuelles symétriques de ±0,35 rad, différentes des courses A2.
Initial state: no moving ailerons in the mesh; current symmetric outputs of ±0.35 rad differ from A2 travel.
Quota après alpha.17 : 78 % hebdomadaires restants. / Quota after alpha.17: 78% weekly remaining.

VIS-78A : [relevés FR](docs/construction/54-releves-ailerons.md) / [EN survey](docs/en/construction/54-releves-ailerons.md). Sept réponses initiales JSBSim archivées ; aucune modification du modèle. / Seven initial JSBSim responses archived; no model change.

### VIS-78B — Construire les éléments mobiles / Build moving assemblies

- [x] Utiliser J48/J49 pour séparer les éléments intérieur et extérieur ; vérifier le joint sur J2. / Use J48/J49 to separate inboard and outboard assemblies; check the joint on J2.
- [x] Placer les axes près du bord avant inférieur montré par J49 ; documenter les dégagements estimés. / Place axes near the lower leading edge shown by J49; document estimated clearances.
- [x] Construire des volumes fermés et retirer la peau fixe correspondante, sans modifier le contour extérieur au neutre. / Build closed volumes and remove the corresponding fixed skin, without changing the neutral outer outline.
- [x] Vérifier les quatre objets, leur symétrie et les courses A2 ; synchroniser commandes, textures et animation. / Check four objects, symmetry and A2 travel; synchronize controls, textures and animation.
- [x] Mesurer les dégagements et comparer avant/après dans les mêmes vues, puis dans FlightGear. / Measure clearances and compare before/after in the same views, then in FlightGear.
- [x] Publier alpha.18 après documentation FR/EN, reconstruction du tutoriel, contrôles et fermeture de FlightGear. / Publish alpha.18 after FR/EN documentation, workbook rebuild, checks and FlightGear shutdown.

La largeur des jeux n’est pas cotée dans les planches examinées. La position du joint sur J2 doit rester distincte d’une mesure de jeu.
Gap widths are not dimensioned in the examined drawings. The J2 joint location must remain distinct from a gap measurement.

VIS-78B : [atelier 55 FR](docs/construction/55-ailerons-mobiles.md) / [EN workshop 55](docs/en/construction/55-ailerons-mobiles.md). Les jeux, le profil et la réponse de vol restent des approximations ; charnières et tringles détaillées restent ouvertes. / Clearances, section and flight response remain approximations; detailed hinges and rods remain open.


VIS-78B publié : [alpha.18](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.18), révision `b2052f0`. Les 148 tests et quatre contrôles GitHub ont réussi. Archive et empreintes vérifiées ; cinq fichiers de géométrie, d’animation et de vol identiques au paquet testé dans FlightGear.
VIS-78B published: alpha.18, revision `b2052f0`. All 148 tests and four GitHub checks passed. Archive and hashes verified; five geometry, animation and flight files match the FlightGear-tested package.

### VIS-79 — Revoir la verrière et l’espace arrière / Review canopy and rear space

Ce lot reprend VIS-05c.3, C46-06/07 et VIS-58.4. La porte arrière reste un travail distinct de la verrière avant.
This stage resumes VIS-05c.3, C46-06/07 and VIS-58.4. The rear door remains separate work from the front canopy.

- [x] **VIS-79A — Relevés / Survey.** Relire les planches de verrière, A1 et A12 ; retrouver les photographies et les annotations du mainteneur. Mesurer le bombé, le montant incliné, le raccord d’aile et la limite arrière. Distinguer les cotes écrites des estimations graphiques. / Reread canopy drawings, A1 and A12; locate photographs and maintainer annotations. Measure crown, sloping frame, wing junction and rear limit. Distinguish written dimensions from graphic estimates.
- [x] **VIS-79B — Diagnostic / Diagnosis.** Superposer dessus et profil sans déformer le scan. Relever la cloison, le siège, le passager et le hauban dans un même repère ; ne pas confondre le centre de gravité du pilote avec son dossier. Publier les écarts et les incertitudes avant correction. / Overlay top and side without distorting the scan. Locate the bulkhead, seat, occupant and strut in one frame; do not treat the pilot centre of gravity as a backrest position. Publish differences and uncertainty before correction.
- [x] **VIS-79C — Correction / Correction.** Corriger les écarts établis par le diagnostic. Faire suivre vitrage, cadres, joints et pièces voisines ; garder le vitrage central entre les ailes et la poignée de nez distincte. Préserver les pièces déjà cotées. / Correct differences established by the diagnosis. Keep glazing, frames, seals and adjacent parts aligned; retain central glazing between wings and the separate nose handle. Preserve dimensioned parts.
- [x] **VIS-79D — Ouverture / Opening.** Vérifier 0, 25, 50, 75 et 100 % dans FlightGear, vues extérieure et intérieure, avec et sans occupants. Rechercher les traversées du nez, du tableau, de l’aile et des occupants. Distinguer constat visuel et test géométrique. Vérifier refus en vol et commande répétée ; fermer les séances. / Check 0, 25, 50, 75 and 100% in FlightGear, inside and outside, with and without occupants. Check interference with nose, panel, wing and occupants. Distinguish visual findings from geometry tests. Check airborne refusal and repeated commands; close sessions.
- [x] **VIS-79E — Publication / Publication.** Mettre à jour recettes et documentation illustrée FR/EN. Exécuter les contrôles concernés, reconstruire le tutoriel, puis publier une nouvelle préversion SemVer si le modèle change. Garder ouverts les points non démontrés. / Update recipes and illustrated FR/EN documentation. Run relevant checks, rebuild the workbook, then publish a new SemVer prerelease if the model changes. Keep unproven items open.

Quota après alpha.18 : 73 % hebdomadaires restants ; poursuite vers le seuil demandé de 50 %.
Quota after alpha.18: 73% weekly remaining; continue towards the requested 50% threshold.

VIS-79A : [atelier 56 FR](docs/construction/56-releves-verriere.md) / [EN workshop 56](docs/en/construction/56-releves-verriere.md). E15 et E16 relus ; calage de proportions distinct des cotes. Trente captures alpha.18 et 14 assertions natives archivées. / E15 and E16 reviewed; proportion alignment kept separate from dimensions. Thirty alpha.18 captures and 14 native assertions archived.
VIS-79B/D restent ouverts : préciser les écarts du cadre avant, les dégagements géométriques près de la racine et les gros plans intérieurs arrière avant correction. / VIS-79B/D remain open: resolve front-frame differences, root geometric clearance and rear interior close-ups before correction.


### VIS-79B.1 — Mesurer puis supprimer le contact cadre/aile / Measure and remove frame/wing contact

Le sondage préliminaire des sommets exportés trouve des points du cadre, du joint et des vis mobiles dans le volume de l’aile. Le contact apparaît près de la fermeture, entre 0 et 10 % dans ce sondage. Ce résultat doit être confirmé par un contrôle reproductible ; il ne mesure pas encore toutes les collisions de l’appareil.
A preliminary exported-vertex probe finds moving-frame, seal and fastener points inside the wing volume. Contact occurs near closure, between 0 and 10% in this probe. Confirm this finding with a reproducible check; it does not yet measure all aircraft collisions.

- [x] Construire un contrôle indépendant sur les triangles exportés, avec points témoins, tolérance et cas de vérification connus. Identifier chaque pièce en contact. / Build an independent check on exported triangles, with witness points, tolerance and known verification cases. Identify each contacting part.
- [x] Examiner sommets intérieurs et traversées de faces sur 137 poses, avec pas fins près de la fermeture (ateliers 57/58). / Examine interior vertices and face crossings at 137 poses, with finer steps near closure (workshops 57/58).
- [ ] Certifier les tangences coplanaires et le mouvement entre les poses ; ces limites restent hors du contrôle actuel. / Certify coplanar tangencies and motion between poses; these limits remain outside the current check.
- [x] Corriger le raccord du cadre, du joint et des fixations en gardant les ailes cotées. Faire suivre le vitrage si nécessaire, sans ouvrir une fente visible au neutre. Documenter tout jeu choisi comme estimation. / Correct the frame, seal and fastener junction while retaining dimensioned wings. Move glazing if needed without leaving a visible neutral gap. Document chosen clearances as estimates.
- [x] Refaire superpositions E15/A12 et gros plans FlightGear au neutre, au début du mouvement et à pleine ouverture. Contrôler les occupants, puis fermer les séances. / Repeat E15/A12 overlays and FlightGear close-ups at neutral, early motion and full opening. Check occupants, then close sessions.
- [x] Synchroniser recettes, tests et documentation FR/EN ; publier alpha.19 seulement après contrôles et vérification du paquet. / Synchronize recipes, tests and FR/EN documentation; publish alpha.19 only after checks and package verification.

VIS-79A est intégré par la proposition nº 14, révision `dc658d1`. Quota vérifié : 71 % hebdomadaires restants.
VIS-79A is merged through pull request 14, revision `dc658d1`. Checked quota: 71% weekly remaining.

VIS-79B.1, diagnostic : [atelier 57 FR](docs/construction/57-contacts-verriere.md) / [EN workshop 57](docs/en/construction/57-contacts-verriere.md). Les 137 positions confirment des sommets intérieurs jusqu’à 10 % et des traversées de faces jusqu’à 12 %. Neuf cas géométriques connus réussissent. Les contacts coplanaires et le mouvement continu restent hors certification. Correction, superpositions et nouveaux essais FlightGear restent ouverts ; alpha.18 inchangée.
VIS-79B.1 diagnosis: 137 positions confirm interior vertices through 10% and face crossings through 12%. Nine known geometry cases pass. Coplanar contacts and continuous motion remain uncertified. Correction, overlays and new FlightGear tests remain open; alpha.18 unchanged.

VIS-79B.1, correction alpha.19 : [atelier 58 FR](docs/construction/58-degagement-cadre.md) / [EN workshop 58](docs/en/construction/58-degagement-cadre.md). Cadre, joint et vis avancés progressivement de 20 mm au maximum, valeur estimée. Aucun contact détecté aux 137 positions ; 158 tests réussis, tutoriel reconstruit, 41 paires de traductions vérifiées. Superpositions E15/A12, 50 captures du paquet complet et 14 assertions natives conservées ; séances FlightGear fermées. Ailes, vitrage et pivot inchangés. Publication en attente des contrôles GitHub et du paquet final.
VIS-79B.1 alpha.19 correction: frame, seal and screws gradually moved forward by up to an estimated 20 mm. No contact detected at 137 poses; 158 tests passed, workbook rebuilt, 41 translation pairs checked. E15/A12 overlays, 50 complete-package captures and 14 native assertions retained; FlightGear sessions closed. Wings, glazing and pivot unchanged. Publication awaits GitHub checks and the final package.

La silhouette du sommet et du montant avant reste ouverte. Les contacts coplanaires et le mouvement entre les positions ne sont pas certifiés.
Crown and front-frame silhouette remain open. Coplanar contacts and motion between sampled positions are not certified.

Alpha.19 publiée : https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.19 ; révision deb2ffd. Quatre contrôles GitHub et empreintes des quatre fichiers publiés vérifiés. Quota : 68 % hebdomadaires restants.
Alpha.19 published at revision deb2ffd. Four GitHub checks and hashes of all four uploaded assets verified. Quota: 68% weekly remaining.

### VIS-79B.2 — Revoir le montant avant et le bombé / Review front rim and crown

- [x] Comparer E15, A12 et les photos de profil sans changer le calage pour masquer un écart. Distinguer verre, cadre et raccord fixe. / Compare E15, A12 and side photographs without changing alignment to hide a difference. Distinguish glazing, frame and fixed junction.
- [x] Relever la pente du bord avant et la petite bosse près de la jonction d’aile. Noter les différences entre dessins et photos, sans attribuer de cote constructeur aux mesures graphiques. / Measure front-edge slope and the small crown near the wing junction. Record drawing/photo differences without treating graphic measurements as manufacturer dimensions.
- [x] Corriger les écarts confirmés en gardant la continuité avec le nez, le cadre, le joint, les fixations et le vitrage central. Préserver le dégagement de l’aile acquis en alpha.19. / Correct confirmed differences while retaining continuity with nose, frame, seal, fasteners and central glazing. Preserve wing clearance achieved in alpha.19.
- [x] Répéter superpositions dessus/profil, contrôle géométrique et vues natives fermées, entrouvertes et ouvertes ; vérifier les occupants et fermer FlightGear. / Repeat top/side overlays, geometry checks and native closed, partly open and open views; check occupants and close FlightGear.
- [x] Documenter FR/EN, reconstruire les recettes, exécuter les tests concernés et publier une préversion SemVer seulement après vérification du paquet. / Document in FR/EN, rebuild recipes, run relevant tests and publish a SemVer prerelease only after package verification.

VIS-79B.2, candidat alpha.20 : [atelier 59 FR](docs/construction/59-bord-avant-verriere.md) / [EN workshop 59](docs/en/construction/59-bord-avant-verriere.md). Petit bord avant incliné de 25 mm estimés ; nez, verre et cadre raccordés. Repère E15 : écart de 16,2 à 4,2 pixels, marge de lecture de 8 pixels. La photo reste compatible, mais était déjà dans sa marge avant correction. Bombé conservé ; comparaison A12/A1 régénérée. Les 160 tests passent, ainsi que la reconstruction et 42 paires FR/EN. Cinquante captures natives et 14 assertions vérifiées ; FlightGear fermé. Publication en attente des contrôles GitHub.
VIS-79B.2 alpha.20 candidate: small front rim sloped by an estimated 25 mm; nose, glass and frame connected. E15 landmark distance changes from 16.2 to 4.2 pixels, within an 8-pixel reading margin. The photograph remains compatible but was already within its margin before correction. Crown retained; A12/A1 comparisons regenerated. All 160 tests pass, along with workbook rebuild and 42 FR/EN pairs. Fifty native captures and 14 assertions checked; FlightGear closed. Publication awaits GitHub checks.

Alpha.20 publiée : [version GitHub](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.20), révision 9d37d11. Quatre contrôles GitHub réussis ; 64 fichiers du paquet et quatre fichiers publiés vérifiés. Quota : 65 % hebdomadaires restants. La validation visuelle globale reste ouverte.
Alpha.20 published at revision 9d37d11. Four GitHub checks passed; 64 package files and four uploaded assets verified. Quota: 65% weekly remaining. Overall visual acceptance remains open.

### VIS-49A/B — Reprendre la porte arrière / Resume the rear door

Ce lot reprend la demande initiale de porte oblique et d’ouverture vers l’arrière. La verrière avant reste distincte.
This stage resumes the original request for a sloping door opening rearward. The front canopy remains separate.

- [x] Relire les planches de porte et de fenêtre du manuel. Relever références, applicabilité, charnières, verrou et éventuelles cotes. / Reread manual door and window plates. Record references, applicability, hinges, latch and any printed dimensions.
- [x] Comparer les photos annotées aux panneaux actuels en profil et trois-quarts. Identifier le côté, le contour inférieur effilé, le vitrage et la bande bleue. / Compare annotated photographs with current side and oblique panels. Identify side, tapered lower outline, glazing and blue stripe.
- [ ] Établir l’axe et le sens d’ouverture à partir des preuves. Chercher une référence complémentaire si le manuel ne suffit pas ; distinguer course documentée et course estimée. / Establish hinge axis and opening direction from evidence. Seek another reference if the manual is insufficient; distinguish documented and estimated travel.
- [ ] Corriger le contour attesté, puis séparer et animer les pièces si le mécanisme est établi. Conserver la continuité de coque et de livrée en position fermée. / Correct the supported contour, then separate and animate parts if the mechanism is established. Retain closed shell and livery continuity.
- [x] Vérifier au sol, aux positions intermédiaires, avec et sans occupants. Contrôler aile, hauban, verrière et siège ; fermer FlightGear. / Check on the ground and at intermediate positions, with and without occupants. Check wing, strut, canopy and seat clearance; close FlightGear.
- [x] Mettre à jour tutoriel, références et contrôles FR/EN. Publier une préversion SemVer après vérification du paquet si la géométrie change. / Update FR/EN workbook, references and checks. Publish a SemVer prerelease after package verification if geometry changes.

VIS-49A : [atelier 60 FR](docs/construction/60-releves-porte.md) / [EN workshop 60](docs/en/construction/60-releves-porte.md). E1–E7 relus : porte entoilée jusque 379, métallique depuis 380, verrou révisé depuis 570. Superposition E4 archivée : contour actuel en U au lieu du triangle. Porte droite distincte de la fenêtre gauche. Charnières sous le montant avant ; sens et course à confirmer avant animation. Cotes de sections relevées, aucune dimension totale inventée. Modèle alpha.20 inchangé.
VIS-49A: E1–E7 reviewed: fabric door through 379, metal from 380, revised latch from 570. E4 overlay archived: current U outline differs from the triangle. Right door distinct from left window. Hinges below forward edge; direction and travel require confirmation before animation. Section dimensions recorded; no total dimensions invented. Alpha.20 model unchanged.

### VIS-49B.1 — Corriger le contour fermé / Correct the closed outline

Plan fondé sur l’atelier 60. Le dessin E4 sert aux proportions ; les photos confirment le triangle. Les dimensions totales restent estimées.
Plan based on workshop 60. E4 supplies proportions; photographs confirm the triangle. Overall dimensions remain estimates.

- [x] Retirer le faux contour inférieur gauche. Garder la fenêtre gauche et son cadre. / Remove the false lower left outline. Retain the left window and its frame.
- [x] Remplacer le U droit par un contour triangulaire. Raccorder le point arrière au seuil et la pointe basse au montant avant. / Replace the right U with a triangular outline. Join the rear point to the sill and the lower tip to the forward edge.
- [x] Calculer le contour sur les facettes réelles de la coque exportée, après leurs transformations. Éviter une ligne flottante ou enfouie. / Compute the outline on actual exported shell facets after their transforms. Avoid a floating or buried line.
- [x] Garder les vitrages et la coque fermés dans ce lot. Préparer la découpe mobile séparément ; ne pas annoncer une porte fonctionnelle. / Retain closed glazing and shell in this stage. Prepare moving-panel splitting separately; do not claim an operational door.
- [x] Comparer avant/après sur E4 et photos, puis vues FlightGear droite/gauche, avec et sans occupants. Fermer les séances. / Compare before/after on E4 and photographs, then right/left FlightGear views with and without occupants. Close sessions.
- [x] Synchroniser recette, tests ciblés et atelier FR/EN. Vérifier le paquet avant une publication SemVer alpha.21. / Synchronize recipe, targeted tests and FR/EN workshop. Verify the package before a SemVer alpha.21 release.


VIS-49B.1, candidat alpha.21 : [atelier 61 FR](docs/construction/61-contour-porte.md) / [EN workshop 61](docs/en/construction/61-contour-porte.md). Contour droit triangulaire, faux contour gauche retiré ; 113 autres groupes inchangés. Profondeur de 430 mm estimée. Deux nouveaux tests et ancienne hypothèse de double porte corrigée ; 162 tests réussis. Tutoriel reconstruit et 44 paires FR/EN vérifiées. Seize captures avant/après, deux séances FlightGear fermées. Publication en attente de CI et du paquet final ; porte toujours fixe.
VIS-49B.1 alpha.21 candidate: triangular right outline, false left outline removed; 113 other groups unchanged. Estimated 430 mm depth. Two new tests and obsolete twin-door assumption corrected; 162 tests passed. Workbook rebuilt and 44 FR/EN pairs checked. Sixteen before/after captures, both FlightGear sessions closed. Publication awaits CI and the final package; door still fixed.


Alpha.21 publiée : [version GitHub](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.21), révision `4ef01bd`. Quatre contrôles GitHub, 64 fichiers du paquet et quatre fichiers publiés vérifiés. Porte toujours fixe.
Alpha.21 published at revision `4ef01bd`. Four GitHub checks, 64 package files and four published assets verified. Door still fixed.

### VIS-49C.1 — Séparer la peau inférieure de porte / Separate lower door skin

Le contour alpha.21 et les planches E4/E7 servent de références. Ce lot prépare une pièce distincte ; il ne fixe pas encore sa course.
The alpha.21 outline and plates E4/E7 supply references. This stage prepares a separate part; it does not establish its travel.

- [x] Découper les faces du flanc droit suivant le triangle existant. Conserver leur surface, leurs positions et leurs raccords. / Split right-side faces along the existing triangle. Preserve surface, positions and seams.
- [x] Créer un groupe distinct pour la peau inférieure. Ne laisser aucune copie fixe sous ce panneau. / Create a separate lower-skin group. Leave no fixed copy under this panel.
- [x] Transférer la peinture et la grille de contrôle avec les mêmes coordonnées de texture. Vérifier la couverture et la sélection des couches. / Transfer paint and inspection grid with identical texture coordinates. Check coverage and layer selection.
- [x] Vérifier absence de trous, doubles faces et perte de surface. Comparer les silhouettes avant/après par superposition. / Check for holes, duplicate faces and surface loss. Compare before/after silhouette overlays.
- [x] Vérifier les modes brut, peint et quadrillé dans FlightGear, puis fermer la séance. Garder porte et vitrage fermés. / Check plain, painted and grid modes in FlightGear, then close the session. Keep door and glazing closed.
- [x] Synchroniser les recettes et documenter FR/EN avec images. Publier alpha.22 après tests et contrôle du paquet. / Synchronize recipes and document FR/EN with images. Publish alpha.22 after tests and package checks.

VIS-49C.1 : panneau distinct de 17 faces, 113 groupes inchangés. 164 tests réussis, tutoriel reconstruit, douze captures natives et séance fermée. Atelier 62 FR/EN ; publication alpha.22 en attente de CI.
VIS-49C.1: separate 17-face panel, 113 groups unchanged. 164 passing tests, workbook rebuilt, twelve native captures and session closed. FR/EN workshop 62; alpha.22 publication awaits CI.


Alpha.22 publiée : [version GitHub](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.22), révision `7624d86`. Quatre contrôles GitHub réussis, paquet et quatre fichiers publiés vérifiés.
Alpha.22 published at revision `7624d86`. Four GitHub checks passed; package and four uploaded assets verified.

### VIS-49C.2/D — Préparer et vérifier le mouvement de porte / Prepare and check door movement

E4 et E7 identifient deux charnières sous le montant avant. Le vitrage latéral actuel rejoint le dessus de l’aile ; sa partie haute doit être examinée avant rotation.
E4 and E7 identify two hinges below the forward edge. Current side glazing reaches the wing upper surface; its upper part requires inspection before rotation.

- [x] Définir un axe d’essai sur les deux charnières représentées. Séparer valeurs documentées, positions relevées et course estimée. / Define a trial axis through the two illustrated hinges. Separate documented values, traced positions and estimated travel.
- [x] Mesurer les contacts du vitrage actuel avec les ailes pendant une rotation extérieure. Conserver témoins et limites du contrôle. / Measure current glazing contacts with wings during outward rotation. Retain witnesses and check limitations.
- [x] Délimiter vitre latérale mobile et raccord fixe sous l’aile. Séparer cadres, joints et fixations ; garder la coque fermée à zéro. / Bound the moving side window and fixed wing junction. Separate frames, seals and fittings; retain a closed shell at zero.
- [x] Vérifier le mouvement avec aile, hauban, verrière, siège et occupants. Corriger les intersections attestées avant exposition d’une commande. / Check motion against wing, strut, canopy, seat and occupants. Correct confirmed intersections before exposing a control.
- [x] Si les dégagements sont établis, ajouter une commande au sol indépendante de la verrière. Contrôler ouverture, fermeture, arrêt et refus en vol. / If clearances are established, add a ground control independent of the canopy. Check opening, closing, stopping and in-flight refusal.
- [x] Comparer aux photos, aux planches et dans FlightGear ; fermer les séances. Documenter FR/EN, vérifier les recettes et publier une préversion si le modèle change. / Compare photographs, manual plates and FlightGear; close sessions. Document FR/EN, check recipes and publish a prerelease if the model changes.

VIS-49C.2/D, alpha.23 : [atelier 63 FR](docs/construction/63-ouverture-porte.md) / [EN workshop 63](docs/en/construction/63-ouverture-porte.md). Porte mobile avec commande indépendante au sol ; doublure, cadres et fixations séparés. 166 tests réussis, tutoriel reconstruit, 46 paires FR/EN, 167 poses sans traversée détectée et séparation latérale des occupants contrôlée. Quinze assertions natives et 46 captures FlightGear ; séances fermées. Publication en attente de CI. Axe, course, jeux et petites dimensions estimés ; clic physique et fidélité réelle du mécanisme restent ouverts.
VIS-49C.2/D, alpha.23: moving door with independent ground control; separate liner, frames and fittings. 166 passing tests, rebuilt workbook, 46 FR/EN pairs, 167 poses without detected crossings and checked lateral occupant separation. Fifteen native assertions and 46 FlightGear captures; sessions closed. Publication awaits CI. Estimated axis, travel, gaps and small dimensions; physical clicks and real mechanism fidelity remain open.

Alpha.23 publiée : [version GitHub](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.23), révision `bb9b101`. Quatre contrôles GitHub réussis, 66 fichiers du paquet vérifiés et quatre empreintes distantes identiques.
Alpha.23 published at revision `bb9b101`. Four GitHub checks passed, 66 package files verified and four matching remote asset hashes.

### VIS-79B.3 — Situer le passager et le dossier / Locate the occupant and backrest

Reprendre la demande d’un passager sous l’aile et d’un dossier aligné avec le hauban. Garder les centres de gravité distincts des limites du siège.
Resume the request for an occupant beneath the wing and a backrest aligned with the strut. Keep centres of gravity separate from seat boundaries.

- [x] Relire A12, les planches de sièges et les photos annotées. Identifier les cotes, les points graphiques et les limites de perspective. / Reread A12, seat plates and annotated photos. Identify dimensions, graphic landmarks and perspective limits.
- [x] Extraire les limites du dossier, des coussins, des occupants et des haubans du paquet publié. Comparer avec les stations de chargement, sans déplacer le modèle de vol sur une simple silhouette. / Extract backrest, cushions, occupant and strut bounds from the released package. Compare loading stations without moving the flight model from a silhouette alone.
- [x] Produire une superposition de profil avec les mêmes repères A12. Ajouter un gros plan arrière, une vue de dessus et un contrôle des dégagements. / Produce a profile overlay with the same A12 anchors. Add a rear close-up, top view and clearance check.
- [x] Décrire les écarts confirmés avant correction. Si nécessaire, planifier séparément la correction et préserver les dimensions attestées. / Describe confirmed discrepancies before correction. If needed, plan correction separately and preserve documented dimensions.
- [x] Comparer dans FlightGear, fermer la séance et publier le diagnostic illustré FR/EN avec ses limites. Garder alpha.23 si le modèle reste inchangé. / Compare in FlightGear, close the session and publish the illustrated FR/EN diagnosis with limitations. Retain alpha.23 if the model is unchanged.

VIS-79B.3 (plan initial nommé B.2, identifiant déjà utilisé) : [atelier 64 FR](docs/construction/64-dossier-passager.md) / [EN workshop 64](docs/en/construction/64-dossier-passager.md). Dossier dans la zone longitudinale du hauban ; corps et tête séparés du dossier. Superposition A12, dessus isolé et dix captures natives ; deux séances fermées. Aucun déplacement justifié par ces preuves ; alpha.23 conservée. Forme moulée, appuis et bras de chargement restent à contrôler.
VIS-79B.3 (initial plan called B.2, an identifier already used): backrest within the longitudinal strut region; body and head separated from the backrest. A12 overlay, isolated top view and ten native captures; two sessions closed. No move justified by this evidence; alpha.23 retained. Moulded shape, support and loading arms remain open.

Contrôles VIS-79B.3 : trois tests du calage, analyse du script et 47 paires de traduction réussis. Rapport avec empreintes du paquet publié.
VIS-79B.3 checks: three alignment tests, script lint and 47 translation pairs passed. Report includes published-package hashes.

### VIS-79B.4 — Distinguer dossier et protection de tête / Separate backrest and head protector

Les planches B22/B23 ajoutent la protection de tête 33326-1, son panneau 33326-7 et les habillages de racine. Ne pas confondre ces pièces avec le dossier B15.
Plates B22/B23 add head protector assembly 33326-1, panel 33326-7 and wing-root liners. Keep these parts distinct from the B15 backrest.

- [x] Relever B22/B23 et le gros plan du cockpit vide ; identifier les pièces sans attribuer de dimension absente. / Read B22/B23 and the empty-cabin photograph; identify parts without assigning missing dimensions.
- [x] Capturer le panneau gris depuis le cockpit dans FlightGear ; vérifier demi-lune, moulage et raccord supérieur. Fermer la séance. / Capture the grey panel from inside FlightGear; inspect the half-moon opening, moulding and upper junction. Close the session.
- [x] Extraire une vue de face et des coupes du panneau exporté. Distinguer la forme visible et la profondeur non mesurée. / Extract a front view and sections of the exported panel. Separate visible shape from unmeasured depth.
- [x] Documenter FR/EN les écarts confirmés, puis planifier la correction justifiée. Conserver alpha.23 si ce lot reste un diagnostic. / Document confirmed differences in FR/EN, then plan the supported correction. Retain alpha.23 if this stage remains diagnostic.

VIS-79B.4 partiel : [atelier 65 FR](docs/construction/65-protection-tete.md) / [EN workshop 65](docs/en/construction/65-protection-tete.md). B22/B23 identifie la protection de tête distincte du dossier. Vues et coupe du maillage enregistrées. Cinq séances natives fermées ; limite de caméra identifiée, puis désactivée dans le test seulement. Quatre captures finales à 180° vérifiés. L’éclairage sombre empêche encore de valider le moulage. Alpha.23 inchangée.
VIS-79B.4 partial: B22/B23 identifies the head protector separately from the backrest. Mesh views and section saved. Five native sessions closed; camera limit identified and disabled in the test only. Four final captures at verified 180°. Dark lighting still prevents moulding validation. Alpha.23 unchanged.

Arrêt demandé : quota hebdomadaire à 50 % restants. Reprendre par l’éclairage, les normales et les détails du panneau gris ; ne pas cocher la validation du moulage.
Requested stop: weekly quota at 50% remaining. Resume with lighting, normals and grey-panel details; do not mark moulding acceptance complete.

### VIS-79B.5 — Contrôler les normales du panneau / Check panel normals

- [x] Mesurer l’orientation des faces du panneau gris exporté ; comparer le côté regardant le pilote au côté arrière. / Measure exported grey-panel face orientation; compare the pilot-facing and rear sides.
- [x] Séparer une erreur de normale d’un manque de lumière ; documenter le résultat FR/EN avant correction. / Separate a normal-direction error from missing light; document the result in FR/EN before correction.
- [x] Conserver la géométrie publiée tant que le diagnostic de rendu n’est pas achevé. / Retain published geometry until the rendering diagnosis is complete.

VIS-79B.5 : 62 triangles du panneau orientés vers la queue, 31 dans le fond de demi-lune, deux triangles dégénérés. Correction locale à réaliser, puis comparaison native sous éclairage identique. Le diagnostic ne prouve pas la cause complète de l’assombrissement.
VIS-79B.5: 62 panel triangles face aft, plus 31 half-moon backing triangles and two degenerate triangles. Local correction remains, followed by native comparison under identical lighting. The diagnosis does not prove the full cause of darkening.

### VIS-79C.1 — Corriger la demi-lune / Correct the half-moon

- [x] Conserver le témoin alpha.23 ; mesurer orientation, aire et limites des trois groupes concernés. / Retain the alpha.23 baseline; measure orientation, area and bounds of the three affected groups.
- [x] Inverser uniquement les faces de raccord et le fond ; trianguler explicitement sans triangles nuls. / Reverse only junction faces and backing; triangulate explicitly without zero-area triangles.
- [x] Ajouter un contrôle de non-régression ; reconstruire le tutoriel et vérifier les autres groupes inchangés. / Add a regression check; rebuild the workbook and verify unchanged other groups.
- [x] Comparer avant/après dans FlightGear avec caméra et lumière identiques ; fermer les séances. / Compare before/after in FlightGear with identical camera and lighting; close sessions.
- [x] Documenter FR/EN avec images ; versionner alpha.24, vérifier le paquet et mettre GitHub à jour. / Document FR/EN with images; version alpha.24, verify the package and update GitHub.

VIS-79C.1 : 93 triangles réorientés, deux triangles nuls supprimés ; limites, surfaces et 120 autres groupes inchangés. Atelier 66 FR/EN illustré, reconstruction vérifiée, 166 tests existants et nouveau contrôle réussis. Quatre captures natives ; séance fermée. Panneau encore sombre : éclairage et fidélité du moulage restent ouverts. Publication alpha.24 après CI.
VIS-79C.1: 93 triangles reoriented, two zero-area triangles removed; bounds, areas and 120 other groups unchanged. Illustrated FR/EN workshop 66, verified reconstruction, 166 existing tests and new check passed. Four native captures; session closed. Panel remains dark: lighting and moulding accuracy remain open. Publish alpha.24 after CI.

### VIS-79C.2 — Éclairer et examiner le panneau gris / Light and inspect the grey panel

- [x] Conserver alpha.24 comme témoin. Relire B22/B23 et la photo du cockpit vide ; distinguer cotes et estimations. / Retain alpha.24 as baseline. Review B22/B23 and the empty-cabin photo; separate dimensions and estimates.
- [x] Examiner matériau, normales, effets et lumière dans FlightGear. Identifier la cause avant de modifier le rendu. / Inspect material, normals, effects and light in FlightGear. Identify the cause before changing rendering.
- [x] Corriger localement le rendu du panneau ; préserver la réaction à la lumière et les autres pièces. / Correct panel rendering locally; preserve its light response and other parts.
- [x] Comparer avant/après et vérifier tête, épaules, demi-lune et raccords. Documenter les limites de forme non cotées. / Compare before/after and inspect head, shoulders, half-moon and seams. Document undimensioned shape limits.
- [x] Ajouter les contrôles utiles, synchroniser les recettes et reconstruire le tutoriel. Fermer les séances FlightGear. / Add useful checks, synchronize recipes and rebuild the workbook. Close FlightGear sessions.
- [x] Documenter FR/EN avec images, versionner selon SemVer et publier sur GitHub après vérification. / Document in FR/EN with images, apply SemVer and publish to GitHub after verification.

### Revue des états — lot91 / Status review — stage91

Revue croisée du ROADMAP, du CHANGELOG, des ateliers 28–66 et des publications GitHub. Une case cochée indique le travail décrit, pas une validation générale de fidélité.
Cross-review of ROADMAP, CHANGELOG, workshops 28–66 and GitHub releases. A checked box records the described work, not overall fidelity acceptance.

- C46-01 à C46-07 : atelier 28, puis reprises 56–59 et diagnostic 64. Géométrie historique réalisée ; acceptation finale distincte. / Workshop 28, later work 56–59 and diagnosis 64. Historical geometry completed; final acceptance remains separate.
- EXT-47b et DIM-53b : atelier 35 et rapports du lot56. Deux roues, appuis et roulage calculés ; seul l’appui droit dispose du gros plan natif. EXT-47c reste ouvert. / Workshop 35 and stage56 reports. Both wheels, contacts and computed rolling; only right contact has a native close-up. EXT-47c stays open.
- VIS-48b/c/d : atelier 29 et contrôles du lot48. VIS-48a.2 est remplacé par le repère documenté x = 3,514 m ; l’ancienne valeur 3,56 m ne doit pas être appliquée. / Workshop 29 and stage48 checks. Documented x = 3.514 m supersedes VIS-48a.2; do not apply the old 3.56 m value.
- DIM-51c : pages E12–E17 recherchées, atelier 30. Aucune cote extérieure exploitable retrouvée ; recherche terminée, dimension non certifiée. / Pages E12–E17 reviewed, workshop 30. No usable outer dimension found; search complete, dimension uncertified.
- VIS-58.1/.2 et VIS-66.1/.2 : ateliers 36–40 et 42. Le dessous constructeur manque ; VIS-66.3 reste ouvert pour cette comparaison. / Workshops 36–40 and 42. Manufacturer underside drawing missing; VIS-66.3 remains open for that comparison.
- VIS-71 : travaux repris dans les ateliers 44–55, jusqu’à alpha.18. Incidence absolue et profil restent des limites distinctes. / Work continued in workshops 44–55 through alpha.18. Absolute incidence and section remain separate limitations.
- VIS-49a/d/e et quatre lignes VIS-49A/B : ateliers 60–63, alpha.21–23. Le mécanisme réel et la course restent à confirmer ; VIS-49b/c ne sont pas cochés. / Workshops 60–63, alpha.21–23. Real mechanism and travel still need confirmation; VIS-49b/c remain unchecked.
- VIS-79B et B.4 : ateliers 64–67. Diagnostic et inspection réalisés ; profondeur du moulage et acceptation finale restent ouverts. / Workshops 64–67. Diagnosis and inspection completed; moulding depth and final acceptance remain open.

Alpha.24 est publiée, révision `94b1c1d` ; quatre contrôles GitHub réussis, 66 fichiers du paquet et quatre empreintes distantes vérifiés.
Alpha.24 is published at revision `94b1c1d`; four GitHub checks passed, 66 package files and four remote hashes verified.

Les cases de traduction intégrale, essais avec débutants, identification des équipements, dimensions non confirmées et validation réelle restent ouvertes.
Full translation, beginner trials, equipment identification, unconfirmed dimensions and real-world validation remain open.

### VIS-79C.3 — Affiner la forme après contrôle / Refine shape after inspection

- [x] Comparer le creux de tête, actuellement aplati, à l’arrondi visible de DET-06. Relever des repères et leur incertitude avant correction. / Compare the currently flattened head recess with DET-06's rounded shape. Trace landmarks and uncertainty before correction.
- [x] Vérifier largeur des épaules, contour du panneau et raccord supérieur sur des vues comparables ; conserver la profondeur comme estimation faute de cote. / Check shoulder width, panel outline and upper junction in comparable views; retain depth as an estimate without dimensions.

- [x] Archiver alpha.25 et relever DET-06 avec B22/B23. Séparer silhouette visible, perspective et profondeur non cotée. / Archive alpha.25 and trace DET-06 with B22/B23. Separate visible outline, perspective and undimensioned depth.
- [x] Arrondir le creux de tête et sa transition vers les épaules ; préserver le bord, le passage de sangle, les fixations et les dégagements. / Round the head recess and shoulder transition; preserve edges, strap passage, fasteners and clearances.
- [x] Mesurer symétrie, normales, triangles nuls, limites et pièces inchangées. Comparer les coupes avant/après. / Measure symmetry, normals, zero-area triangles, bounds and unchanged parts. Compare before/after sections.
- [x] Comparer dans FlightGear, caméra et lumière reprises, avec et sans occupants. Fermer les séances. / Compare in FlightGear with repeated camera and lighting, with and without occupants. Close sessions.
- [x] Synchroniser la recette, reconstruire le tutoriel et documenter FR/EN avec images et limites. / Synchronize the recipe, rebuild the workbook and document in FR/EN with images and limitations.
- [x] Versionner alpha.26, contrôler le paquet, mettre GitHub à jour et conserver l’acceptation visuelle explicite ouverte. / Version alpha.26, verify the package, update GitHub and retain explicit visual acceptance as open.

VIS-79C.2 : matériau local sans émission, maillage inchangé, neuf captures jour/nuit et trois séances fermées. Atelier 67 FR/EN, superposition, contrôle du moulage et reconstruction. Le creux de tête et les proportions demandent encore VIS-79C.3 ; aucune dimension réelle n’est certifiée. Version de ce lot : 0.1.0-alpha.25.
VIS-79C.2: local non-emissive material, unchanged mesh, nine day/night captures and three closed sessions. FR/EN workshop 67, overlay, moulding inspection and reconstruction. Head recess and proportions still require VIS-79C.3; no real dimensions are certified. Stage version: 0.1.0-alpha.25.

Contrôle de publication lot91 : le premier envoi inclut la fusion historique `94b1c1d`, sans mention DCO. Ses contrôles d’envoi échouent sur cette mention ; les commits du lot91 sont signés. Historique publié conservé, prochaines fusions avec mention explicite. Ce défaut de traçabilité reste enregistré ; il n’est pas un échec de géométrie.
Stage91 publication check: the initial push includes historical merge `94b1c1d` without a DCO trailer. Push checks fail on that trailer; stage91 commits are signed. Published history is preserved; future merges use an explicit trailer. This traceability defect remains recorded; it is not a geometry failure.

VIS-79C.3 : arrondi et transition corrigés, déplacement maximal de 18,37 mm ; 121 autres groupes inchangés. Bords et passage de sangle conservés ; corps et tête séparés du panneau. Atelier 68 FR/EN, coupes, superposition et six captures natives ; séance fermée. Recette reconstruite, version alpha.26. Profondeur estimée et acceptation visuelle finale restent ouvertes.
VIS-79C.3: curvature and transition corrected, maximum displacement 18.37 mm; 121 other groups unchanged. Edges and strap passage retained; body and head separated from panel. FR/EN workshop 68, sections, overlay and six native captures; session closed. Workbook rebuilt, version alpha.26. Estimated depth and final visual acceptance remain open.

### VIS-79D.1 — Recontrôler alpha.26 / Recheck alpha.26

- [x] Capturer cinq positions, trois vues, avec et sans occupants. / Capture five positions, three views, with and without occupants.
- [x] Exécuter les 14 assertions natives et fermer la séance. / Run 14 native assertions and close the session.
- [x] Examiner les images et publier le bilan FR/EN. Ne pas certifier les collisions continues. / Inspect images and publish FR/EN findings. Do not certify continuous collisions.

VIS-79D.1 : 30 captures, 14 assertions natives réussies, deux séances fermées. Cadrage cockpit insuffisant : revue des contacts ouverte. [Bilan FR](docs/construction/69-ouverture-alpha26.md) / [EN](docs/en/construction/69-ouverture-alpha26.md).
VIS-79D.1: 30 captures, 14 native assertions passed, two sessions closed. Cockpit framing insufficient: contact review remains open. Alpha.26 unchanged.

### VIS-79D.2 — Cadrer les contacts / Frame contact areas

- [x] Reprendre les vues cockpit vers la charnière, le nez et les occupants ; enregistrer les caméras réellement utilisées. / Reframe cockpit views towards hinge, nose and occupants; record actual cameras.
- [x] Capturer 0/25/50/75/100 %, avec et sans occupants ; rejeter les images vides. / Capture 0/25/50/75/100%, with and without occupants; reject empty images.
- [x] Examiner les contacts visibles et distinguer les zones masquées ; rejouer les assertions natives et fermer FlightGear. / Inspect visible contacts and distinguish hidden areas; rerun native assertions and close FlightGear.
- [x] Publier les preuves FR/EN ; clore uniquement la portée effectivement vérifiée. / Publish FR/EN evidence; close only the verified scope.

VIS-79D.2 : 60 captures, 14 assertions par séance, 137 poses sans contact avec les ailes. Deux séances fermées. Contrôle visuel aux cinq poses terminé ; zones masquées et mouvement continu non certifiés. [FR](docs/construction/70-cadrage-cockpit.md) / [EN](docs/en/construction/70-cadrage-cockpit.md).
VIS-79D.2: 60 images, 14 assertions per session, 137 poses without wing contact. Two sessions closed. Five-pose visual check complete; hidden areas and continuous motion not certified.

### VIS-79D.3 — Finaliser les preuves / Finalize evidence

- [x] Refaire les vues avant sans menu aux cinq positions, avec et sans occupants. / Retake forward views without menus at five positions, with and without occupants.
- [x] Vérifier les images, fermer FlightGear et compléter le bilan FR/EN. / Inspect images, close FlightGear and complete FR/EN findings.
- [x] Vérifier les contrôles GitHub et intégrer la demande de fusion. / Verify GitHub checks and merge the pull request.

VIS-79D.3 : dix vues sans menu, 14 assertions réussies, séance fermée. / Ten views without menus, 14 assertions passed, session closed.

### VIS-79E.1 — Vérifier la publication / Verify publication

- [x] Reconstruire le tutoriel dans un dossier neuf et vérifier les sources et traductions. / Rebuild the workbook in a new directory and check sources and translations.
- [x] Relier les ateliers 69–70 aux deux sommaires et publier un bilan des preuves et limites. / Link workshops 69–70 from both indexes and publish evidence and limitations.
- [x] Mettre à jour GitHub après les contrôles ; conserver alpha.26 si le modèle reste identique. / Update GitHub after checks; retain alpha.26 if the model stays identical.

VIS-79E.1 : reconstruction sans écart, sources et 53 paires FR/EN vérifiées. Alpha.26 conservée ; VIS-79C reste ouvert pour acceptation visuelle et cotes inconnues.
VIS-79E.1: workbook rebuilt without differences; sources and 53 FR/EN pairs checked. Alpha.26 retained; VIS-79C stays open for visual acceptance and unknown dimensions.

### VIS-79C.4 — Confronter les preuves du moulage / Compare moulding evidence

- [x] Relire B22/B23 et DET-06 ; distinguer pièce, rembourrage, garniture et dimensions inconnues. / Reread B22/B23 and DET-06; distinguish part, padding, trim and unknown dimensions.
- [x] Reprendre une vue native vide et occupée ; fermer FlightGear puis comparer les formes visibles. / Retake empty and occupied native views; close FlightGear and compare visible shapes.
- [x] Documenter FR/EN les concordances et écarts ; ne clôturer que les éléments prouvés. / Document FR/EN matches and differences; close only supported items.

- [x] VIS-79C.5 : identifier le volume rectangulaire en vue vide et séparer effet de lumière et relief géométrique avant correction. / Identify the rectangular volume in the empty view and separate lighting from geometric relief before correction.

### VIS-79C.5a — Identifier le volume en vue vide / Identify the empty-view volume

- [x] Extraire les faces des sièges et leur matériau ; retrouver la recette qui les produit. / Extract seat faces and material; locate their generating recipe.
- [x] Consigner les dimensions exportées et la limite du diagnostic avant de modifier le modèle. / Record exported dimensions and diagnostic limits before changing the model.

- [x] VIS-79C.5b : masquer uniquement `sieges` dans un paquet temporaire et comparer la vue vide avant de reconstruire les coussins. / Hide only `sieges` in a temporary package and compare the empty view before rebuilding cushions.

#### VIS-79C.5b — Essai isolé / Isolated test

- [x] Copier alpha.26 dans un paquet temporaire ; ajouter un sélecteur au seul groupe `sieges`. / Copy alpha.26 into a temporary package; add a selector only to `sieges`.
- [x] Comparer visible/masqué sans occupants avec caméra fixe ; conserver les captures et fermer FlightGear. / Compare visible/hidden without occupants at a fixed camera; retain images and close FlightGear.
- [x] Vérifier le maillage inchangé et consigner le résultat FR/EN. / Verify the unchanged mesh and record FR/EN findings.

- [x] VIS-79C.6 : reconstruire les coussins bleus avec épaisseur et coins arrondis ; contrôler les occupants et la recette complète. / Rebuild blue cushions with thickness and rounded corners; check occupants and the complete recipe.

### VIS-79C.6 — Construire les coussins / Build cushions

- [x] Remplacer les deux faces planes par des volumes bleus fermés à coins arrondis ; conserver les repères de placement. / Replace two flat faces with closed blue volumes and rounded corners; retain placement references.
- [x] Signaler épaisseur et rayons estimés ; vérifier normales, reconstruction et occupants dans FlightGear. / Label estimated thickness and radii; check normals, reconstruction and occupants in FlightGear.
- [x] Documenter FR/EN et publier une nouvelle préversion seulement après validation du candidat. / Document FR/EN and publish a new prerelease only after candidate validation.

Essai initial VIS-79C.6, résolu par VIS-79C.7 : matériau confirmé ; 226 paires de triangles en traversée par occupant détaillé. Corriger les contacts avant publication. / Initial VIS-79C.6 trial, resolved by VIS-79C.7: material confirmed; 226 crossing triangle pairs per detailed occupant. Correct contacts before release.

### VIS-79C.7 — Dégager les coussins / Clear cushion contacts

- [x] Comparer les limites des occupants, du panneau et des coussins ; distinguer repères d’occupant et surface d’appui. / Compare occupant, panel and cushion bounds; distinguish occupant references from support surfaces.
- [x] Placer les volumes derrière le dos et devant le panneau, puis vérifier les deux niveaux de détail. / Place volumes behind the back and ahead of the panel, then check both detail levels.
- [x] Refaire les vues natives et la reconstruction ; documenter les dimensions estimées FR/EN. / Repeat native views and workbook rebuild; document estimated dimensions in FR/EN.

### VIS-79C.8 — Valider le candidat / Validate the candidate

- [x] Vérifier les volumes fermés, les normales et les dégagements des coussins ; exécuter les contrôles du dépôt. / Check closed volumes, normals and cushion clearances; run repository checks.
- [x] Comparer les captures natives au manuel et à DET-06 ; consigner les écarts restants sans inventer de cotes. / Compare native captures with the manual and DET-06; record remaining differences without invented dimensions.
- [x] Réconcilier le ROADMAP et le CHANGELOG, documenter FR/EN, puis publier alpha.27 après les contrôles GitHub. / Reconcile ROADMAP and CHANGELOG, document in FR/EN, then publish alpha.27 after GitHub checks.

### VIS-79C.9 — Délimiter le creux supérieur / Define the upper recess

- [x] Remplacer la transition diffuse par un raccord elliptique fini, sans augmenter la profondeur estimée ni déplacer le contour. / Replace the diffuse transition with a finite elliptical blend without increasing estimated depth or moving the outline.
- [x] Synchroniser la recette ; contrôler normales, symétrie, bords et occupants. / Synchronize the recipe; check normals, symmetry, edges and occupants.
- [x] Comparer avant/après dans FlightGear, conserver les preuves FR/EN et fermer la séance. / Compare before/after in FlightGear, retain FR/EN evidence and close the session.

VIS-79C.9 : transition elliptique corrigée, contour conservé, 121 autres groupes inchangés. Aucune traversée franche du corps ou de la tête arrière. Deux vues natives, séance fermée. Profondeur estimée et acceptation visuelle restent ouvertes.
VIS-79C.9: corrected elliptical transition, retained outline, 121 other groups unchanged. No proper crossings with the rear body or head. Two native views, session closed. Estimated depth and visual acceptance remain open.

Validation alpha.27 : 171 tests réussis, reconstruction sans écart, sources et 53 paires FR/EN vérifiées. / Alpha.27 validation: 171 tests passed, workbook rebuilt without differences, sources and 53 FR/EN pairs checked.

Publication alpha.27 : PR #30 fusionnée après quatre contrôles réussis. Paquet construit depuis `1b1da0b`, archive et quatre empreintes GitHub vérifiées. Comparaison au candidat natif identique, hors aperçu ajouté et fins de ligne XML/Nasal. VIS-79C reste ouvert pour acceptation visuelle et dimensions non cotées.
Alpha.27 release: PR #30 merged after four successful checks. Package built from `1b1da0b`, archive and four GitHub digests verified. Native candidate matches except added preview and XML/Nasal line endings. VIS-79C remains open for visual acceptance and undimensioned details.

### VIS-79C.10 — Revue finale du moulage / Final moulding review

- [x] Relire B22/B23 et les photos DET-02/06 ; séparer les cotes constructeur des estimations. / Reread B22/B23 and DET-02/06 photographs; separate manufacturer dimensions from estimates.
- [x] Reprendre les vues vide et occupée du paquet alpha.27 dans FlightGear ; vérifier les contacts et fermer la séance. / Retake empty and occupied views of the alpha.27 package in FlightGear; check contacts and close the session.
- [x] Fournir une comparaison illustrée FR/EN et une conclusion par élément ; corriger uniquement les écarts établis. / Provide an illustrated FR/EN comparison and a conclusion for each item; correct only established differences.
- [x] Réconcilier les cases du plan et le CHANGELOG ; publier les preuves sur GitHub. Garder les mesures inconnues et l’acceptation du mainteneur explicites. / Reconcile plan checkboxes and CHANGELOG; publish evidence on GitHub. Keep unknown measurements and maintainer acceptance explicit.

#### VIS-79C.11 — Resserrer le haut du panneau / Narrow the upper panel

- [x] Réduire progressivement les côtés au-dessus du passage de sangle, selon B22 et DET-06. Largeur estimée, sans cote constructeur. / Gradually narrow the sides above the strap opening, using B22 and DET-06. Estimated width, not a manufacturer dimension.
- [x] Replacer les fixations supérieures sur la surface ; conserver le creux central et l’ouverture. / Place upper fasteners on the surface; retain the central recess and opening.
- [x] Vérifier les normales, la symétrie, les contacts et les vues natives avant/après ; synchroniser la recette FR/EN. / Check normals, symmetry, contacts and native before/after views; synchronize the recipe and FR/EN explanation.
- [x] Publier alpha.28 après les contrôles ; les harnais VIS-80 restent dans leur branche séparée. / Publish alpha.28 after checks; VIS-80 harness changes remain on their separate branch.

### VIS-79C.12 — Limites restantes / Remaining limits

- [x] Obtenir l’acceptation visuelle du mainteneur sur les vues de l’atelier 71. / Obtain maintainer visual acceptance of workshop 71 views.
- [ ] Confirmer largeur et profondeur par un relevé coté fiable avant toute déclaration dimensionnelle. / Confirm width and depth with reliable measurements before any dimensional claim.

VIS-79C : corrections des écarts établis terminées ; acceptation et cotes inconnues suivies séparément ci-dessus. / Established geometry differences corrected; acceptance and unknown dimensions tracked separately above.

Publication alpha.28 : PR #31 fusionnée après quatre contrôles GitHub réussis. Paquet issu de `dda6533`, identique au candidat natif hors aperçu ajouté et fins de ligne XML/Nasal. Archive et quatre empreintes publiées vérifiées. 171 tests et 54 paires FR/EN réussis ; deux séances FlightGear fermées. VIS-79C.12 reste ouvert. / Alpha.28 publication: PR #31 merged after four successful GitHub checks. Package built from `dda6533`, matching the native candidate except added preview and XML/Nasal line endings. Archive and four published digests verified. 171 tests and 54 FR/EN pairs passed; both FlightGear sessions closed. VIS-79C.12 remains open.

### VIS-80 — Rendre les harnais portés visibles / Make worn harnesses visible

- [x] Relire les photos DET-01/02/06 et les mentions du manuel ; distinguer dimensions connues et estimations. / Reread DET-01/02/06 photographs and manual references; distinguish known dimensions from estimates.
- [x] Mesurer les traversées des sangles avec les vêtements dans les deux niveaux de détail ; identifier la cause. / Measure strap crossings with clothing at both detail levels; identify the cause.
- [x] Corriger le cheminement visible, la largeur et les réglages sans inventer les ancrages cachés. Synchroniser la recette. / Correct visible routing, width and adjusters without inventing hidden anchors. Synchronize the recipe.
- [x] Vérifier les contacts et les vues natives avant/arrière ; conserver les images, fermer FlightGear et documenter FR/EN. / Check contacts and native front/rear views; retain images, close FlightGear and document in FR/EN.
- [x] Publier la prochaine préversion après les contrôles ; garder le harnais au repos et les ancrages non documentés ouverts. / Publish the next prerelease after checks; keep resting harnesses and undocumented anchors open.

### VIS-80.1 — Intégrer et publier les harnais / Integrate and publish harnesses

- [x] Reprendre les vues avant/arrière sur le panneau alpha.28, avec cadrage dégagé ; comparer au même cadrage avant correction. / Retake front/rear views with the alpha.28 panel and a clear camera; compare the same framing before correction.
- [x] Vérifier les contacts des sangles, les recettes et les contrôles complets ; fermer les séances FlightGear. / Check strap clearances, recipes and full checks; close FlightGear sessions.
- [x] Documenter les références K1–K3 et DET-02, les limites et les captures dans l’atelier 72 FR/EN. / Document K1–K3 and DET-02 references, limitations and captures in FR/EN workshop 72.
- [x] Publier alpha.29 après les contrôles GitHub ; ne pas réutiliser alpha.28. / Publish alpha.29 after GitHub checks; do not reuse alpha.28.

- [ ] VIS-80.2 : documenter et réaliser l’épaisseur, les retours cachés, les ancrages et le harnais au repos lorsque les références le permettent. / Document and implement thickness, hidden returns, anchors and resting harnesses when references support them.

Publication alpha.29 : PR #32 fusionnée après quatre contrôles GitHub réussis. Archive issue de `0dfb567`, vérifiée contre le candidat natif hors aperçu et fins de ligne des textes XML/Nasal/effets. Quatre empreintes GitHub vérifiées. 172 tests et 55 paires FR/EN réussis ; deux séances FlightGear fermées. VIS-80.2 reste ouvert. / Alpha.29 publication: PR #32 merged after four successful GitHub checks. Archive built from `0dfb567`, checked against the native candidate except preview and XML/Nasal/effect text line endings. Four GitHub digests verified. 172 tests and 55 FR/EN pairs passed; both FlightGear sessions closed. VIS-80.2 remains open.

### VIS-80.3 — Donner un volume aux sangles portées / Give worn straps volume

- [x] Relire K1–K3 et DET-02 ; conserver l’épaisseur comme estimation, sans cote constructeur. / Reread K1–K3 and DET-02; keep thickness as an estimate, not a manufacturer dimension.
- [x] Fermer chaque sangle d’épaule et ventrale, avec raccords partagés et chants ; préserver la face proche du vêtement. / Close each shoulder and lap strap with shared joints and side walls; retain the clothing-side face.
- [x] Vérifier fermeture, normales, faces non nulles et contacts aux deux niveaux de détail ; synchroniser la recette. / Check closure, normals, nonzero faces and clearances at both detail levels; synchronize the recipe.
- [x] Comparer les vues natives avant/après, fermer FlightGear, documenter FR/EN avec images et publier alpha.30 après les contrôles. / Compare native before/after views, close FlightGear, document FR/EN with images and publish alpha.30 after checks.

Les retours cachés et le harnais au repos restent dans VIS-80.2. / Hidden returns and resting harnesses remain in VIS-80.2.

Publication alpha.30 : PR #33 fusionnée après quatre contrôles GitHub réussis. 173 tests, reconstruction et 55 paires FR/EN vérifiés. Paquet construit depuis `74dac8a`, comparé au candidat natif ; archive et quatre empreintes GitHub vérifiées. Séance FlightGear fermée. Retours cachés, ancrages et harnais au repos restent ouverts dans VIS-80.2. / Alpha.30 publication: PR #33 merged after four successful GitHub checks. 173 tests, workbook reconstruction and 55 FR/EN pairs verified. Package built from `74dac8a`, compared with the native candidate; archive and four GitHub digests verified. FlightGear session closed. Hidden returns, anchors and resting harnesses remain open in VIS-80.2.

### VIS-81 — Identifier la commande de largage arrière / Identify the rear release control

- [x] Retrouver le dessin et la nomenclature du largage dans le manuel ; distinguer commandes avant/arrière et crochets. / Locate the release drawing and parts list in the manual; distinguish front/rear controls and hooks.
- [x] Relever les pièces et positions du modèle ; comparer aux photos sans attribuer de fonction à l’objet rouge/blanc masqué. / Survey model parts and positions; compare photographs without assigning a function to the obscured red/white object.
- [x] Documenter les cotes disponibles, les repères et les inconnues FR/EN avec images ; corriger seulement les écarts établis. / Document available dimensions, references and unknowns in FR/EN with images; correct only established differences.
- [x] Vérifier dans FlightGear les détails concernés et fermer la séance ; publier les preuves et toute correction validée sur GitHub. / Check relevant details in FlightGear and close the session; publish evidence and any validated correction on GitHub.

### VIS-79C.13 — Recontrôle du modèle courant / Recheck the current model

- [x] Relire B22/B23 et DET-06 ; relever les limites des cotes. / Review B22/B23 and DET-06; record dimensional limits.
- [x] Comparer le panneau alpha.30 à alpha.28 et vérifier les contrôles géométriques existants. / Compare the alpha.30 panel with alpha.28 and run existing geometry checks.
- [x] Reprendre les vues natives vide et occupée ; examiner le moulage et fermer FlightGear. / Capture empty and occupied native views; inspect the moulding and close FlightGear.
- [x] Ajouter les preuves FR/EN à l’atelier 71 et au CHANGELOG ; publier sur GitHub sans cocher les mesures inconnues. / Add FR/EN evidence to workshop 71 and CHANGELOG; publish on GitHub without marking unknown dimensions complete.

Diagnostic historique VIS-81 : D44–D48 identifiés, deux boutons R-16 confirmés. Le montage absent a depuis été ajouté dans VIS-81.1 ; station exacte et course restent estimées. [Bilan FR](docs/construction/73-commandes-largage.md) / [EN](docs/en/construction/73-commandes-largage.md). Deux vues natives, séance fermée. / D44–D48 identified, two R-16 knobs confirmed. The rear installation was later added in VIS-81.1; exact station and travel remain estimated. Two native views, session closed.


### VIS-81.1 — Construire la commande arrière identifiée / Build the identified rear control

- [x] Placer une poignée distincte en haut à gauche du dossier avant, selon le manuel de vol 4.16 (PDF 12, papier 22). / Place a separate handle at the top left of the front seat back, following flight manual 4.16 (PDF 12, printed 22).
- [x] Représenter bouton, tube et guide selon D44/D45 ; déclarer diamètre, station précise et saillie comme estimations. / Represent knob, tube and fairlead using D44/D45; label diameter, exact station and projection as estimates.
- [x] Vérifier les volumes, les contacts avec dossier et occupants aux deux niveaux de détail, et synchroniser la recette. / Check volumes and clearances against backrest and occupants at both detail levels, and synchronize the recipe.
- [x] Comparer dans FlightGear, fermer la séance, documenter FR/EN et publier alpha.31 après les contrôles ; interaction de remorquage séparée. / Compare in FlightGear, close the session, document FR/EN and publish alpha.31 after checks; towing interaction stays separate.

Le manuel de vol établit maintenant le côté gauche et le dossier avant. Les cotes exactes et la course restent inconnues. / The flight manual now establishes the left side and front backrest. Exact dimensions and travel remain unknown.

Validation du mainteneur reçue : moulage VIS-79C accepté visuellement. Les cotes inconnues restent ouvertes. VIS-81.1 est maintenant terminé selon le bilan de publication ci-dessous. / Maintainer validation received: VIS-79C moulding visually accepted. Unknown dimensions remain open. VIS-81.1 is now complete, as recorded in the publication report below.

Publication alpha.31 : PR #36 fusionnée, 174 tests et quatre contrôles GitHub réussis. Archive et quatre empreintes vérifiées. Vue finale prise depuis le paquet publié, séance fermée. Géométrie du candidat identique ; indices de matériaux du tableau finalisés dans le paquet. Interaction, mesures réelles et détails cachés restent ouverts. / Alpha.31 published: PR #36 merged, 174 tests and four GitHub checks passed. Archive and four asset digests verified. Final view captured from the published package, session closed. Candidate geometry matches; panel material indices finalized in the package. Interaction, actual measurements and hidden details remain open.

### VIS-81.2 — Activer le largage commun / Enable the shared release

- [x] Définir une action commune aux poignées avant et arrière, au menu et au clavier. / Define one action for both handles, menu and keyboard.
- [x] Relier cette action aux crochets natifs de FlightGear ; vérifier les forces JSBSim et les limites de compatibilité. / Connect this action to native FlightGear hitches; check JSBSim forces and compatibility limits.
- [x] Ajouter un retour visible et un état FR/EN ; distinguer la course estimée des mesures du manuel. / Add visible feedback and FR/EN status; distinguish estimated travel from manual dimensions.
- [x] Vérifier les deux postes, les actions répétées, l'absence de câble et la réinitialisation de l’affichage dans FlightGear. / Check both seats, repeated actions, no cable and display reset in FlightGear.
- [x] Documenter les preuves avec images FR/EN, fermer FlightGear, publier une version SemVer et vérifier GitHub. / Document evidence with FR/EN images, close FlightGear, publish a SemVer version and verify GitHub.

Périmètre : commande de largage fonctionnelle. Les performances de remorquage et de treuillage restent expérimentales et demandent une recette distincte. / Scope: functional release control. Aerotow and winch performance remain experimental and require separate acceptance tests.

- [ ] Confirmer la touche o avec un clavier physique ; l’automatisation envoie la touche nulle 0. / Confirm the o key with a physical keyboard; automation sends null key 0.

[Bilan VIS-81.2 FR](docs/construction/74-largage-fonctionnel.md) / [EN](docs/en/construction/74-largage-fonctionnel.md). Plan commité : `1b1c637`.

Publication alpha.32 : PR #37 fusionnée (`f053c83`), 176 tests et quatre contrôles GitHub réussis. Les 62 fichiers de l’appareil correspondent au paquet essayé dans FlightGear, hors fins de ligne. Quatre fichiers publiés vérifiés. / Alpha.32 published: PR #37 merged (`f053c83`), 176 tests and four GitHub checks passed. All 62 aircraft files match the package tested in FlightGear, apart from line endings. Four published assets verified.

### VIS-81.3 — Vérifier le câble natif / Check the native cable

- [x] Relire le montage D44–D48 et les limites du lot précédent ; conserver les dimensions estimées comme telles. / Review D44–D48 and previous limitations; keep estimated dimensions labelled.
- [x] Accrocher un câble natif au sol dans une séance isolée ; vérifier son état et son affichage. / Attach a native cable on the ground in an isolated session; check its state and display.
- [x] Tester le largage arrière puis avant avec une traction calculée par FlightGear, sans injecter la force. / Test rear then front release with force calculated by FlightGear, without injecting force.
- [x] Vérifier la séparation et la force après largage ; corriger seulement un défaut reproduit. / Check separation and force after release; fix only a reproduced defect.
- [x] Publier les images, résultats et limites FR/EN ; fermer FlightGear et mettre à jour GitHub. / Publish FR/EN images, results and limits; close FlightGear and update GitHub.

Ce lot vérifie l'intégration du câble au sol, pas les performances d'un vol remorqué ou d'un treuillage complet. / This stage checks ground cable integration, not complete aerotow or winch-launch performance.

[Bilan VIS-81.3 FR](docs/construction/75-cable-natif.md) / [EN](docs/en/construction/75-cable-natif.md). Plan : `a5306f8`. Essai natif réussi ; séance fermée. / Native test passed; session closed.

Publication : PR #38 fusionnée (`2fbfaf3`), quatre contrôles GitHub réussis. 58 paires de traductions et reconstruction du tutoriel vérifiées. Alpha.32 inchangée. / Published: PR #38 merged (`2fbfaf3`), four GitHub checks passed. 58 translation pairs and workbook reconstruction checked. Alpha.32 unchanged.

### VIS-81.4 — Aligner le câble et le crochet / Align cable and hitch

- [x] Relever le crochet principal dans le manuel D44–D48 et les vues cotées ; distinguer mesures et estimations. / Review the main hitch in manual D44–D48 and dimensioned views; distinguish measurements from estimates.
- [x] Comparer le crochet visible, le point de force JSBSim et l’origine du câble natif dans leurs repères respectifs. / Compare the visible hitch, JSBSim force point and native cable origin in their coordinate frames.
- [x] Corriger tout décalage reproduit ; conserver le petit tube de manutention comme pièce distincte. / Correct any reproduced offset; retain the handling tube as a separate part.
- [x] Vérifier l’accrochage et le largage dans FlightGear avec vues rapprochées et relevés avant/après ; fermer la séance. / Check attachment and release in FlightGear with close views and before/after measurements; close the session.
- [x] Documenter FR/EN avec images, tester les recettes et publier les changements sur GitHub avec SemVer si nécessaire. / Document FR/EN with images, test recipes and publish changes to GitHub with SemVer when needed.

Périmètre : alignement du crochet principal ; le crochet CG optionnel et les performances de lancement restent hors validation. / Scope: main hitch alignment; optional CG hitch and launch performance remain unvalidated.

Diagnostic historique alpha.32 : vide vertical de 211 mm sous la coque, crochet extérieur absent. Conversion native correcte pour le treuil. Au moment du diagnostic, correction géométrique non réalisée : D44–D48 ne cotent pas le raccord ; identifier la variante et construire le crochet avant de recaler le câble. EXT-47e reste ouvert. / Diagnosis: 211 mm vertical gap below the shell, external hook absent. Native winch conversion correct. At diagnosis time, geometry correction not performed: D44–D48 do not dimension the attachment; identify the variant and build the hook before relocating the cable. EXT-47e remains open.

[Bilan FR](docs/construction/76-alignement-cable.md) / [EN](docs/en/construction/76-alignement-cable.md). Plan : `bc90dd7`. Alpha.32 inchangée. / Alpha.32 unchanged.

Publication du diagnostic : PR #39 fusionnée (`79bba37`), 178 tests et quatre contrôles GitHub réussis. 59 paires FR/EN vérifiées ; FlightGear fermé. Correction maintenant réalisée sous forme estimée dans VIS-81.5 ; fidélité constructeur toujours ouverte. / Diagnostic published: PR #39 merged (`79bba37`), 178 tests and four GitHub checks passed. 59 FR/EN pairs checked; FlightGear closed. An estimated correction is now implemented in VIS-81.5; manufacturer fidelity remains open.

### VIS-81.5 — Construire le crochet / Build the hitch

- [x] Définir une géométrie estimée d’après D44, séparée du tube de manutention. / Define estimated geometry from D44, separate from the handling tube.
- [x] Construire le support et le crochet ; aligner le point de traction et le câble. / Build support and hook; align force point and cable.
- [x] Vérifier maillage, recettes et largage natif avec gros plans ; fermer FlightGear. / Check mesh, recipes and native release with close views; close FlightGear.
- [x] Documenter FR/EN avec images, versionner et publier sur GitHub. / Document FR/EN with images, version and publish to GitHub.

Les dimensions restent estimées ; aucune conformité au montage d’un numéro de série précis n’est annoncée. / Dimensions remain estimates; no claim of matching a specific serial-number assembly.

VIS-81.5 : crochet simplifié construit, câble aligné et largages vérifiés ; atelier [FR](docs/construction/77-crochet-nez.md) / [EN](docs/en/construction/77-crochet-nez.md). Les cotes constructeur, la variante et le mécanisme détaillé restent ouverts (EXT-47e). / Simplified hook built, cable aligned and releases checked; manufacturer dimensions, variant and detailed mechanism remain open (EXT-47e).

Publication alpha.33 : PR #40 fusionnée (`5b77f72`), quatre contrôles réussis. Archive ZIP et SHA-256 publiés et empreintes vérifiées ; aucun nouveau PDF. / Alpha.33 published: PR #40 merged (`5b77f72`), four checks passed. ZIP and SHA-256 published and digests verified; no new PDF.

### PED-01 — Leçons pratiques du camp d’été en vidéo / Summer camp practical flying lessons on video

Objectif demandé : reconstituer en vidéo, dans FlightGear, les leçons pratiques de pilotage de planeur données au camp d’été des cadets de l’aviation. / Requested goal: recreate in FlightGear videos the practical glider flying lessons taught at Air Cadet summer camp.

- [ ] Retrouver le programme pratique du camp d’été, son édition et l’ordre des leçons ; vérifier les droits des supports. / Locate the summer camp practical syllabus, its edition and lesson sequence; check source-material rights.
- [ ] Inventorier chaque leçon pratique : préparation, démonstration, exercice de l’élève et retour après le vol, selon les sources confirmées. / Inventory each practical lesson: preparation, demonstration, student exercise and post-flight review, following confirmed sources.
- [ ] Prévoir une vidéo par leçon ou exercice, dans l’ordre de progression du camp. / Plan one video per lesson or exercise, following the camp progression.
- [ ] Définir le public, les prérequis et un objectif vérifiable par vidéo. / Define audience, prerequisites and one checkable objective per video.
- [ ] Écrire des scénarios originaux FR/EN avec références et limites du simulateur. / Write original FR/EN scripts with references and simulator limitations.
- [ ] Produire une leçon pilote dans FlightGear, puis faire vérifier les explications et manœuvres par une personne qualifiée. / Produce a pilot lesson in FlightGear, then have a qualified person review explanations and manoeuvres.
- [ ] Ajouter narration, sous-titres, transcription et description des informations visuelles essentielles dans les deux langues. / Add narration, captions, transcripts and descriptions of essential visual information in both languages.
- [ ] Tester la compréhension avec des débutants ; corriger puis publier et versionner les vidéos et leurs sources. / Test comprehension with beginners; revise, publish and version videos and their sources.

Portée : complément pédagogique, sans prétendre remplacer l’instruction réelle ni représenter une formation officiellement approuvée. Aucune musique protégée à reconstituer. / Scope: supplementary learning material, without claiming to replace real instruction or constitute officially approved training. Do not reconstruct protected music.



### DOC-82 — Réviser la feuille de route / Review the roadmap

Responsable : mainteneur. Livrable : feuille de route organisée et bilan bilingue des preuves.
Owner: maintainer. Deliverable: organized roadmap and bilingual evidence review.

- [x] Consulter le guide de projet Google Drive et les consignes locales. / Read the Google Drive project guide and local instructions.
- [x] Rapprocher les cases des ateliers, rapports et publications ; séparer réalisation et fidélité non confirmée. / Match checkboxes to workshops, reports and releases; separate implementation from unconfirmed fidelity.
- [x] Actualiser le résumé, classer les prochaines étapes et conserver les preuves historiques. / Update the summary, order next steps and preserve historical evidence.
- [x] Vérifier les liens et les traductions modifiées ; commiter et publier le bilan. / Check changed links and translations; commit and publish the review.

Réussite : chaque changement de case possède une preuve ; les limites restent explicites.
Success: every checkbox change has evidence; limitations remain explicit.

### VIS-81.6 — Valider les limites du largage / Validate release limitations

Responsable : mainteneur. Livrable : rapport bilingue avec références et captures natives.
Owner: maintainer. Deliverable: bilingual report with references and native images.

- [ ] Identifier la variante du crochet dans D44–D48 et relever les cotes disponibles ; lister les valeurs encore estimées. / Identify the hook variant in D44–D48 and record available dimensions; list remaining estimates.
- [ ] Confirmer la touche o avec un clavier physique ; conserver le résultat dans VIS-81.2. / Confirm the o key with a physical keyboard; record the result in VIS-81.2.
- [x] Définir un scénario natif reproductible pour le treuil et un autre pour le remorquage aérien, avec résultats attendus. / Define a reproducible native winch scenario and a separate aerotow scenario, with expected results.
- [x] Vérifier raccord, largage et forces au sol ; documenter les limites des performances et fermer les séances. / Check ground connection, release and forces; document performance limits and close sessions.

Réussite : résultats observés comparés aux résultats attendus ; aucun essai au sol présenté comme un vol validé.
Success: observed results compared with expected results; no ground test presented as a validated flight.
Ce lot reprend la touche o de VIS-81.2 et EXT-47e ; il ne crée pas une seconde exigence indépendante.
This stage follows the VIS-81.2 o-key task and EXT-47e; it does not create a second independent requirement.

#### VIS-81.6 — Plan d’exécution / Execution plan

- [x] A — Relire D44–D48 et les numéros de série ; consigner références, cotes absentes et estimations du modèle. / Reread D44–D48 and serial ranges; record references, missing dimensions and model estimates.
- [x] B — Contrôler la liaison clavier o sans confondre appel logiciel, événement synthétique et clavier physique. / Check the o binding without confusing software calls, synthetic events and a physical keyboard.
- [x] C — Rejouer le treuil natif au sol : traction calculée positive, largage avant/arrière, force nulle après une seconde. / Repeat native ground winch checks: positive calculated tension, front/rear release, zero force after one second.
- [x] D — Préparer un remorqueur natif reproductible ; relever raccord, force, état et largage. Identifier toute condition artificielle du scénario. / Prepare a reproducible native tow target; record connection, force, state and release. Identify artificial scenario conditions.
- [x] E — Capturer avant/après, fermer uniquement les séances créées, publier rapport et atelier FR/EN avec limites. / Capture before/after, close only owned sessions, publish report and FR/EN workshop with limits.
- [x] F — Vérifier les contrôles adaptés, synchroniser le tutoriel, commiter et mettre à jour GitHub. / Run relevant checks, synchronize the tutorial, commit and update GitHub.

Critère : ne pas injecter une force pour prétendre valider la traction native. Une fixture de remorqueur n’est pas un vol remorqué validé.
Criterion: do not inject force and claim native tension validation. A tow-target fixture is not a validated tow flight.
Sans numéro de série confirmé, conserver l’identification de variante ouverte. Sans action humaine, conserver l’essai physique ouvert.
Without a confirmed serial number, keep variant identification open. Without human input, keep the physical-key check open.

VIS-81.6 — Bilan technique : [atelier 78 FR](docs/construction/78-limites-largage.md) / [EN](docs/en/construction/78-limites-largage.md).
D44–D48 relus ; deux familles de numéros de série documentées. Variante de l’appareil toujours inconnue.
Treuil natif et cible aérienne artificielle au sol : traction coupée aux deux postes, encore nulle après une seconde.
Le script de la touche o fonctionne ; aucune pression humaine n’a été vérifiée. Séances fermées. Modèle alpha.33 inchangé.
Technical result: D44–D48 reviewed; two serial-number families documented. Aircraft variant still unknown.
Native winch and artificial ground aerotow target: both controls remove tension, still zero after one second.
The o-key script works; no human keypress was checked. Sessions closed. Alpha.33 model unchanged.
Les cases A–F clôturent les vérifications techniques décrites ; VIS-81.6 reste partiel pour la variante et le clavier physique.
Boxes A–F close the described technical checks; VIS-81.6 remains partial for the variant and physical keyboard.

#### VIS-81.6 — Intégration et contrôle des preuves / Integration and evidence check

PR #41 fusionnée le 1 janvier 2027, commit `cc9655b`, après quatre contrôles GitHub réussis.
PR #41 merged on 1 January 2027 at `cc9655b`, after four successful GitHub checks.

- [x] Remplacer les captures aériennes 1 × 1 du second essai par les images valides du premier essai et leur rapport correspondant. / Replace second-run 1 × 1 aerotow captures with valid first-run images and their matching report.
- [x] Vérifier dimensions, empreintes et liens ; publier la correction documentaire FR/EN. / Check dimensions, hashes and links; publish the FR/EN evidence correction.
- [x] Refuser les captures vides dans les essais utilisant Session.screenshot, dont treuil et câble aérien (VIS-81.7). / Reject empty captures in tests using Session.screenshot, including winch and aerotow (VIS-81.7).

Restent ouverts : numéro de série et variante, cotes réelles, touche o physique, treuillage complet et vol remorqué.
Still open: serial number and variant, actual dimensions, physical o key, full winch launch and tow flight.

### VIS-81.7 — Refuser les captures vides / Reject empty captures

Responsable : mainteneur. Livrable : contrôle partagé, tests et bilan bilingue.
Owner: maintainer. Deliverable: shared validation, tests and bilingual report.

- [x] A — Définir les refus : données illisibles, image tronquée, dimensions inférieures à 320 × 180, image uniforme. / Define rejection: unreadable data, truncated image, dimensions below 320 × 180, uniform image.
- [x] B — Valider dans Session.screenshot avant écriture ; protéger les essais treuil et câble aérien, sans reprise silencieuse. / Validate in Session.screenshot before writing; protect winch and aerotow tests without silent retries.
- [x] C — Tester images valides, erreurs et régression 1 × 1 ; vérifier propagation de l’échec et fermeture de séance. / Test valid images, errors and the 1 × 1 regression; check failure propagation and session closure.
- [x] D — Rejouer les deux essais dans FlightGear ; examiner les captures acceptées et documenter les contrôles FR/EN. / Repeat both FlightGear tests; inspect accepted images and document FR/EN checks.
- [x] E — Vérifier sources, traductions et tutoriel ; commiter et publier sur GitHub. / Check sources, translations and workbook; commit and publish to GitHub.

Réussite : aucune capture refusée n’est enregistrée comme preuve ; le rapport indique un échec, et la séance créée est fermée.
Success: no rejected capture is saved as evidence; the report records failure, and the owned session closes.
Limite : une image non uniforme peut montrer le mauvais cadrage. La revue visuelle reste nécessaire.
Limit: a non-uniform image can show the wrong view. Visual review remains necessary.
Les anciens outils qui lisent directement le serveur d’images feront l’objet d’un lot distinct ; aucune couverture globale annoncée.
Older tools that read the image server directly require a separate stage; no global coverage is claimed.

Bilan : [atelier 79 FR](docs/construction/79-captures-valides.md) / [EN](docs/en/construction/79-captures-valides.md).
188 tests réussis. FlightGear : un refus réel 1 × 1, puis 10 images valides examinées ; toutes les séances fermées.
Results: 188 tests passed. FlightGear: one real 1 × 1 rejection, then 10 valid images reviewed; all sessions closed.

- [x] Étendre le contrôle aux 24 anciens outils qui accèdent directement au serveur d’images (VIS-81.8). / Extend the check to the 24 legacy tools that access the image server directly (VIS-81.8).
- [ ] Établir la cause des réponses 1 × 1 intermittentes ; le rejet les détecte sans les réparer. / Establish the cause of intermittent 1 × 1 responses; rejection detects them but does not repair them.

#### VIS-81.7 — Fusion / Merge

- [x] Fusionner la [PR #42](https://github.com/steveprudhomme/sw233-flightgear/pull/42) après les quatre contrôles GitHub réussis, Python 3.11 et 3.13. / Merge PR #42 after all four successful GitHub checks, Python 3.11 and 3.13.

Fusion du 1 janvier 2027 : `ace04de`. Le rejet des captures est intégré ; le modèle reste en alpha.33.
Merged on 1 January 2027: `ace04de`. Capture rejection is integrated; the model remains alpha.33.
À la fusion, les deux tâches ci-dessus restaient ouvertes. L’extension est maintenant réalisée par VIS-81.8.
At merge time, the two tasks above remained open. VIS-81.8 now completes the extension.
Restent également ouverts : variante, cotes réelles, touche o physique, treuillage complet et vol remorqué.
Also still open: variant, actual dimensions, physical o key, full winch launch and tow flight.

### VIS-81.8 — Protéger les anciens outils / Protect legacy tools

Responsable : mainteneur. Livrable : contrôle partagé dans chaque ancien chemin de capture, tests et atelier bilingue.
Owner: maintainer. Deliverable: shared validation in each legacy capture path, tests and bilingual workshop.

- [x] A — Inventorier les accès directs aux images JPEG et PNG. / Inventory direct JPEG and PNG access.
- [x] B — Valider avant écriture, sans reprise ; conserver les exigences locales plus strictes. / Validate before saving, without retries; retain stricter local requirements.
- [x] C — Tester le rejet avant écriture, les images valides et la couverture de l’inventaire. / Test rejection before saving, valid images and inventory coverage.
- [x] D — Vérifier un ancien outil JPEG et un outil PNG dans FlightGear ; fermer les séances créées. / Check a legacy JPEG and PNG tool in FlightGear; close owned sessions.
- [x] E — Publier le bilan illustré FR/EN, les contrôles et les commits sur GitHub. / Publish the illustrated FR/EN report, checks and commits on GitHub.

Réussite : aucune image refusée n’est enregistrée par les chemins inventoriés. Les exceptions restent visibles.
Success: no rejected image is saved by inventoried paths. Exceptions remain visible.
Les séances existantes utilisées par les outils restent sous le contrôle de leur propriétaire.
Existing sessions used by tools remain under their owner's control.
La cause des images 1 × 1 et le bon cadrage restent des vérifications distinctes.
The cause of 1 × 1 images and correct framing remain separate checks.

Bilan : [atelier 80 FR](docs/construction/80-captures-anciennes.md) / [EN](docs/en/construction/80-captures-anciennes.md).
193 tests réussis ; 24 commandes d’aide vérifiées. Essais réels JPEG et PNG : 11 images examinées, réglages restaurés et séances fermées.
Results: 193 tests passed; 24 help commands checked. Live JPEG and PNG tests: 11 reviewed images, restored settings and closed sessions.

- [x] Rejouer les scénarios complets des 22 autres outils dans FlightGear avant de valider leur comportement natif. / Replay full scenarios for the other 22 tools in FlightGear before validating native behaviour.
- [ ] Diagnostiquer la cause intermittente des images 1 × 1 ; conserver la revue visuelle de toute nouvelle preuve. / Diagnose the intermittent cause of 1 × 1 images; retain visual review of all new evidence.

#### VIS-81.8 — Fusion / Merge

- [x] Fusionner la [PR #43](https://github.com/steveprudhomme/sw233-flightgear/pull/43) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #43 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 1 janvier 2027 : `c060c83`. Le contrôle des 24 anciens outils est intégré. Alpha.33 reste inchangée.
Merged on 1 January 2027: `c060c83`. Validation for the 24 legacy tools is integrated. Alpha.33 remains unchanged.
À la fusion, les 22 scénarios d’outils et le diagnostic des images 1 × 1 restaient ouverts. VIS-81.9 documente leur reprise.
At merge time, the 22 tool scenarios and diagnosis of 1 × 1 images remained open. VIS-81.9 documents the replay.
La revue visuelle reste nécessaire. Variante, cotes réelles, touche o physique, treuillage complet et vol remorqué restent à vérifier.
Visual review remains necessary. Variant, actual dimensions, physical o key, full winch launch and tow flight still need verification.

### VIS-81.9 — Rejouer les 22 outils dans FlightGear / Replay 22 tools in FlightGear

Responsable : mainteneur. Livrable : matrice des essais, rapports natifs, images et atelier FR/EN.
Owner: maintainer. Deliverable: test matrix, native reports, images and FR/EN workshop.

- [x] A — Classer les 22 outils : instruments statiques, géométrie et interface, masse et commandes, séquences en vol. / Classify the 22 tools: static instruments, geometry and interface, mass and controls, flight sequences.
- [x] B — Préparer un lanceur séquentiel avec dossiers distincts, délais bornés et fermeture du seul processus créé. / Prepare a sequential runner with separate folders, bounded timeouts and closure of only the owned process.
- [x] C — Exécuter les scénarios complets et options pertinentes ; conserver les échecs sans remplacer leurs preuves. / Run full scenarios and relevant options; preserve failures without replacing their evidence.
- [x] D — Examiner images, mesures et restaurations ; distinguer succès technique et validation visuelle. / Inspect images, measurements and restoration; distinguish technical success from visual validation.
- [x] E — Documenter FR/EN avec images ; vérifier, commiter et publier sur GitHub. / Document in FR/EN with images; check, commit and publish on GitHub.

Un outil n’est validé que si son scénario se termine et si ses preuves sont lisibles. Un blocage reste explicitement ouvert.
A tool is validated only if its scenario completes and its evidence is readable. A blocker remains explicitly open.
Les mesures d’essai ne certifient pas la fidélité physique du modèle ; la comparaison au manuel reste un travail distinct.
Test measurements do not certify model fidelity; comparison with the manual remains separate work.

Bilan : [atelier 81 FR](docs/construction/81-outils-natifs.md) / [EN](docs/en/construction/81-outils-natifs.md).
22 outils, 24 scénarios techniquement réussis après reprises ; 32 séances fermées, 7 refus réels de captures 1 × 1 conservés.
22 tools, 24 technically successful scenarios after repeated attempts; 32 closed sessions, 7 retained real 1 × 1 capture rejections.
1793 images dans les essais réussis retenus ; 83 images examinées et publiées. Les séquences complètes ne sont pas toutes examinées visuellement.
1793 images in retained successful runs; 83 reviewed and published images. Full sequences have not all been visually examined.
196 tests réussis. La réussite technique ne clôt pas les défauts visuels ni la fidélité physique. Alpha.33 reste inchangée.
196 tests passed. Technical success does not close visual defects or physical fidelity checks. Alpha.33 remains unchanged.

- [x] VIS-81.10 — Corriger les cadrages « Poste arrière » et « Vue latérale — spoilers » de `visual_demo`, puis rejouer les sept scènes. / Correct the rear-seat and lateral spoiler views in `visual_demo`, then replay all seven scenes.
- [ ] Établir la cause des captures 1 × 1 intermittentes ; ne pas masquer les refus par une reprise automatique. / Establish the cause of intermittent 1 × 1 captures; do not hide rejections through automatic retries.
- [ ] Compléter la revue visuelle des séquences si elles doivent servir de preuve détaillée ou de vidéo publiée. / Complete visual sequence review before using them as detailed evidence or published video.

#### VIS-81.9 — Fusion / Merge

- [x] Fusionner la [PR #44](https://github.com/steveprudhomme/sw233-flightgear/pull/44) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #44 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 1 janvier 2027 : `63a6fcb`. Le lanceur et les preuves des 22 outils sont intégrés. Alpha.33 reste inchangée.
Merged on 1 January 2027: `63a6fcb`. The runner and evidence for the 22 tools are integrated. Alpha.33 remains unchanged.
À la fusion de la PR #44, trois vérifications restaient ouvertes. VIS-81.10 termine maintenant les cadrages ; les deux autres restent ouvertes.
At PR #44 merge, three checks remained open. VIS-81.10 now completes framing; the other two remain open.
Restent également ouverts : variante, cotes réelles, touche o physique, treuillage complet et vol remorqué.
Also still open: variant, actual dimensions, physical o key, full winch launch and tow flight.

### VIS-81.10 — Cadrer les scènes arrière et latérale / Frame rear and lateral scenes

- [x] A — Relever les limites et réglages de caméra ; comparer avec les captures du lot120. / Inspect camera limits and settings; compare with lot120 captures.
- [x] B — Définir les positions et angles des deux scènes ; préserver et restaurer tous les réglages modifiés. / Define positions and angles for both scenes; preserve and restore all changed settings.
- [x] C — Tester les limites et la restauration après succès ou échec. / Test limits and restoration after success or failure.
- [x] D — Rejouer les sept scènes dans FlightGear ; examiner le poste arrière et les spoilers rentrés et sortis ; fermer les séances. / Replay all seven scenes in FlightGear; inspect the rear seat and retracted and extended spoilers; close sessions.
- [x] E — Publier les preuves et le tutoriel FR/EN ; mettre à jour le CHANGELOG et GitHub. / Publish evidence and the FR/EN workshop; update CHANGELOG and GitHub.

Réussite : siège et harnais visibles dans la scène arrière ; mouvement des spoilers visible dans la scène latérale ; réglages restaurés.
Success: seat and harness visible in the rear scene; spoiler movement visible in the lateral scene; settings restored.
Aucune modification des dimensions ou du modèle de vol. Le diagnostic des captures 1 × 1 reste distinct.
No dimensions or flight-model changes. Diagnosis of 1 × 1 captures remains separate.

Bilan : [atelier 82 FR](docs/construction/82-cadrages-demo.md) / [EN](docs/en/construction/82-cadrages-demo.md).
Sept scènes rejouées : 224 captures valides, 21 images examinées, réglages restaurés et six séances créées fermées.
Seven scenes replayed: 224 valid captures, 21 reviewed images, settings restored and all six created sessions closed.
Deux sondages préalables ont refusé des captures 1 × 1. Leur diagnostic reste ouvert, comme la revue exhaustive avant publication vidéo.
Two preliminary probes rejected 1 × 1 captures. Diagnosis remains open, as does exhaustive review before video publication.
La caméra latérale surélevée est une vue d’inspection. Elle ne représente pas la position des yeux du pilote.
The raised lateral camera is an inspection view. It does not represent the pilot’s eye position.

#### VIS-81.10 — Fusion / Merge

- [x] Fusionner la [PR #45](https://github.com/steveprudhomme/sw233-flightgear/pull/45) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #45 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 1 janvier 2027 : `316ad4d`. Les cadrages corrigés et leurs preuves sont intégrés. Alpha.33 reste inchangée.
Merged on 1 January 2027: `316ad4d`. Corrected framing and its evidence are integrated. Alpha.33 remains unchanged.

Vérifications restantes / Remaining checks:

- [ ] Expliquer les captures 1 × 1 intermittentes sans masquer les refus. / Explain intermittent 1 × 1 captures without hiding rejections.
- [ ] Examiner toutes les images avant publication d’une vidéo. / Review every frame before video publication.
- [ ] Vérifier la variante et les cotes réelles avec les références. / Check the variant and actual dimensions against references.
- [ ] Vérifier la touche physique `o`, le treuillage complet et le vol remorqué. / Check the physical `o` key, a full winch launch and tow flight.
- [ ] Faire essayer la procédure à un lecteur débutant. / Test the procedure with a beginner reader.

### VIS-81.11 — Diagnostiquer les captures 1 × 1 / Diagnose 1 × 1 captures

- [x] A — Examiner les refus conservés et le chemin de capture HTTP de FlightGear. / Inspect retained rejections and FlightGear’s HTTP capture path.
- [x] B — Ajouter un relevé borné des réponses, dimensions, délais et états de rendu ; conserver chaque refus séparément. / Add bounded recording of responses, dimensions, timings and rendering state; retain each rejection separately.
- [x] C — Comparer plusieurs lancements dans FlightGear avec des paramètres explicites ; fermer chaque séance créée. / Compare multiple FlightGear launches with explicit parameters; close every created session.
- [x] D — Distinguer cause démontrée, corrélation et hypothèses ; tester le diagnostic sans assouplir le rejet des captures vides. / Separate demonstrated cause, correlation and hypotheses; test diagnostics without weakening empty-capture rejection.
- [x] E — Documenter la méthode et les résultats en français et en anglais ; publier les preuves et mettre à jour GitHub. / Document methods and results in French and English; publish evidence and update GitHub.

Le diagnostic peut enregistrer une réponse invalide comme pièce d’enquête. Elle ne devient jamais une preuve visuelle acceptée.
Diagnostics may retain an invalid response as investigation evidence. It never becomes accepted visual evidence.
Une série de sondages planifiés ne doit pas transformer un échec antérieur en réussite ni ajouter une reprise silencieuse aux outils.
A planned probe series must not turn an earlier failure into success or add silent retries to tools.

Bilan : [atelier 83 FR](docs/construction/83-diagnostic-captures.md) / [EN](docs/en/construction/83-diagnostic-captures.md).
Deux cycles contrôlés démontrent le lien : fenêtre réduite, réponse 1 × 1 ; fenêtre restaurée, réponse 1280 × 720.
Two controlled cycles demonstrate the link: minimized window, 1 × 1 response; restored window, 1280 × 720 response.
14 séances fermées, dont un arrêt initial du diagnostic ; 104 réponses, 84 acceptées et 20 refusées conservées. 205 tests réussis.
14 closed sessions, including one initial diagnostic stop; 104 responses, 84 accepted and 20 retained rejections. 205 tests passed.
Le diagnostic reste en échec de capture si une réponse est refusée. Aucun assouplissement du garde-fou ni reprise silencieuse.
Diagnostics still report capture failure if any response is rejected. No relaxed guard or silent retries.
La version 0.1.0-alpha.33 reste inchangée. Les validations physiques et la revue vidéo restent ouvertes.
Version 0.1.0-alpha.33 remains unchanged. Physical validations and video review remain open.

#### VIS-81.11 — Fusion / Merge

- [x] Fusionner la [PR #46](https://github.com/steveprudhomme/sw233-flightgear/pull/46) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #46 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 1 janvier 2027 : `d8a1648`. Le diagnostic et ses preuves sont intégrés. Alpha.33 reste inchangée.
Merged on 1 January 2027: `d8a1648`. Diagnostics and their evidence are integrated. Alpha.33 remains unchanged.
La réduction de la fenêtre est une cause reproduite. L’origine des réductions au lancement et l’attribution des anciens refus restent ouvertes.
Window minimization is a reproduced cause. Startup minimization origin and attribution of earlier rejections remain open.
À cette fusion, VIS-81.12 restait entièrement ouvert : prévention dans les lanceurs, essais des états de fenêtre et reproduction sur un autre poste.
At that merge, VIS-81.12 remained entirely open: launcher prevention, window-state tests and reproduction on another computer.
La revue vidéo complète, les validations physiques et l’essai avec un lecteur débutant restent également ouverts.
Full video review, physical validations and beginner reader testing also remain open.

### VIS-81.12 — Prévenir les captures d’une fenêtre réduite / Prevent minimized-window captures

- [ ] Déterminer pourquoi certaines fenêtres démarrent réduites sur ce poste. / Determine why some windows start minimized on this computer.
- [x] Ajouter un contrôle explicite de la fenêtre propre aux lanceurs ; refuser avec un message utile sans masquer un échec. / Add an explicit owned-window check to launchers; reject with a useful message without hiding a failure.
- [x] Tester les fenêtres normales, réduites et ambiguës ; préserver les séances étrangères. / Test normal, minimized and ambiguous windows; preserve unrelated sessions.
- [ ] Reproduire sur un autre poste ; ne pas attribuer les anciens refus sans preuve d’état de fenêtre. / Reproduce on another computer; do not attribute earlier rejections without window-state evidence.

#### VIS-81.12 — Sous-étapes de réalisation / Implementation steps

- [x] A — Inventorier les lanceurs qui créent FlightGear et leurs réglages de fenêtre ; distinguer les faits des causes encore inconnues. / Inventory launchers that create FlightGear and their window settings; distinguish facts from unknown causes.
- [x] B — Partager un contrôle Windows en lecture seule, limité au processus créé ; refuser une fenêtre réduite, absente, ambiguë ou trop petite. / Share a read-only Windows check scoped to the created process; reject minimized, missing, ambiguous or undersized windows.
- [x] C — Contrôler la fenêtre avant de lancer les outils natifs ; vérifier aussi les captures des séances qui connaissent leur processus. / Check the window before launching native tools; also check captures in sessions that know their process.
- [x] D — Tester les refus avant requête, les états ambigus et la fermeture ; conserver le contrôle des images et les protections de séance étrangère. / Test rejection before requests, ambiguous states and shutdown; retain image validation and foreign-session protections.
- [x] E — Rejouer les états normal, réduit et restauré dans FlightGear ; vérifier le refus du lanceur et fermer les séances créées. / Replay normal, minimized and restored states in FlightGear; check launcher rejection and close owned sessions.
- [x] F — Publier le bilan, les limites et le tutoriel FR/EN ; mettre à jour GitHub. / Publish findings, limits and the FR/EN workshop; update GitHub.

Aucune restauration automatique après un refus, aucune reprise silencieuse. Le diagnostic VIS-81.11 garde son accès brut pour reproduire les défauts.
No automatic restoration after rejection and no silent retries. VIS-81.11 diagnostics retain raw access to reproduce failures.
La reproduction sur un autre poste et l’origine exacte des réductions au lancement restent ouvertes sans preuve nouvelle.
Reproduction on another computer and the exact origin of startup minimization remain open without new evidence.

Bilan : 212 tests réussis et 68 paires FR/EN vérifiées. Huit séances FlightGear fermées ; 238 images acceptées et sept examinées visuellement.
Results: 212 tests passed and 68 FR/EN pairs checked. Eight FlightGear sessions closed; 238 images accepted and seven visually reviewed.
Les états normal, réduit et restauré sont vérifiés dans FlightGear. Les fenêtres ambiguës et les protections des séances étrangères sont testées par simulation.
Normal, minimized and restored states are checked in FlightGear. Ambiguous windows and foreign-session protections are tested with mocks.
Les refus restent conservés. Les restaurations explicites appartiennent uniquement aux essais ; aucun rétablissement automatique dans les lanceurs.
Rejections remain recorded. Explicit restoration belongs only to test fixtures; launchers never restore automatically.
Voir [l’atelier 84](docs/construction/84-fenetre-capture.md) et [sa version anglaise](docs/en/construction/84-fenetre-capture.md).
See workshop 84 and its English version for evidence and scope.

- [x] Étendre le contrôle à chaque requête des anciens outils liés au lanceur (VIS-81.13). / Extend checks to each request from launcher-bound legacy tools (VIS-81.13).
- [ ] Vérifier les autres plateformes ; conserver la validation d’image quand le contrôle Windows est indisponible. / Check other platforms; retain image validation when Windows checks are unavailable.

#### Fusion de VIS-81.12 / VIS-81.12 merge

- [x] Fusionner la [PR #47](https://github.com/steveprudhomme/sw233-flightgear/pull/47) après les quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #47 after all four GitHub checks pass with Python 3.11 and 3.13.

Fusion du 2 janvier 2027 : `97bec84`. Les sous-étapes A à F sont intégrées. Aucun nouveau test FlightGear n’est revendiqué pour cette fusion.
Merge on 2 January 2027: `97bec84`. Steps A through F are integrated. No new FlightGear test is claimed for this merge.
Les cases ouvertes ci-dessus restent ouvertes : origine des réductions, autre poste, autres plateformes et contrôle des requêtes directes des anciens outils.
Open items above remain open: minimization causes, another computer, other platforms and direct legacy-tool request checks.
L’attribution des anciens refus, les validations physiques, la revue vidéo complète et l’essai débutant restent à faire.
Attribution of earlier rejections, physical validation, full video review and beginner testing remain outstanding.
Version de l’appareil inchangée : **0.1.0-alpha.33**. / Aircraft version unchanged: **0.1.0-alpha.33**.

### VIS-81.13 — Contrôler chaque capture ancienne / Check every legacy capture

- [x] A — Inventorier les requêtes JPEG et PNG ; isoler le diagnostic brut. / Inventory JPEG and PNG requests; isolate raw diagnostics.
- [x] B — Transmettre le processus et le port du simulateur aux outils enfants, sans modifier l’environnement global. / Pass the simulator process and port to child tools without changing the global environment.
- [x] C — Contrôler chaque requête avant HTTP ; conserver le refus et la validation des images. / Check each request before HTTP; retain rejection and image validation.
- [x] D — Tester les captures répétées, la réduction en cours de test et les protections de séance étrangère. / Test repeated captures, minimization during testing and foreign-session protections.
- [x] E — Vérifier dans FlightGear, conserver les preuves et fermer les séances créées. / Check in FlightGear, retain evidence and close owned sessions.
- [x] F — Documenter en français et en anglais, puis publier les changements sur GitHub. / Document in French and English, then publish changes on GitHub.

Aucune restauration automatique. L’origine des réductions et les essais sur d’autres postes restent ouverts.
No automatic restoration. Minimization causes and testing on other computers remain open.

Bilan : 218 tests réussis, 69 paires FR/EN vérifiées. Trois séances natives fermées : JPEG normal, réduction après une image, PNG normal.
Results: 218 tests passed, 69 FR/EN pairs checked. Three native sessions closed: normal JPEG, minimization after one image, normal PNG.
Les 25 images écrites sont valides ; deux sont examinées visuellement et publiées dans [l’atelier 85](docs/construction/85-captures-repetees.md).
All 25 written images are valid; two are visually reviewed and published in [workshop 85](docs/en/construction/85-captures-repetees.md).
L’intégration couvre 24 outils ; deux outils ont été rejoués dans ce lot. Les preuves des lots précédents ne deviennent pas de nouveaux essais.
Integration covers 24 tools; two tools were replayed in this batch. Earlier evidence does not become new testing.

- [x] Rejouer les autres scénarios natifs avec ce nouveau contrôle par requête (VIS-81.14). / Replay the other native scenarios with the new per-request check (VIS-81.14).
- [ ] Définir un raccord explicite pour les outils lancés seuls sans contexte ; ils conservent la validation d’image. / Define explicit binding for tools started alone without context; they retain image validation.

#### Fusion de VIS-81.13 / VIS-81.13 merge

- [x] Fusionner la [PR #48](https://github.com/steveprudhomme/sw233-flightgear/pull/48) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #48 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 2 janvier 2027 : `119fb59`. Les sous-étapes A à F sont intégrées. Aucun nouvel essai FlightGear n’est revendiqué pour cette fusion.
Merge on 2 January 2027: `119fb59`. Steps A through F are integrated. No new FlightGear test is claimed for this merge.
Les autres scénarios natifs et le raccord des outils sans contexte restent ouverts, ainsi que les autres postes et plateformes.
Other native scenarios and binding for tools without context remain open, together with other computers and platforms.
L’origine des réductions, l’attribution des anciens refus, les validations physiques, la revue vidéo complète et l’essai débutant restent à faire.
Minimization causes, attribution of earlier rejections, physical validation, full video review and beginner testing remain outstanding.
Version de l’appareil inchangée : **0.1.0-alpha.33**. / Aircraft version unchanged: **0.1.0-alpha.33**.

### VIS-81.14 — Rejouer les autres scénarios natifs / Replay remaining native scenarios

- [x] A — Recenser les 22 outils restants et les deux variantes obliques ; exclure les deux outils déjà vérifiés dans VIS-81.13. / List the 22 remaining tools and two oblique variants; exclude the two tools already checked in VIS-81.13.
- [x] B — Préparer des séances isolées avec le contexte par capture ; consigner toute restauration initiale du banc. / Prepare isolated sessions with per-capture context; record any initial fixture restoration.
- [x] C — Exécuter les 24 scénarios, conserver chaque refus et fermer chaque processus créé. / Run the 24 scenarios, retain every rejection and close every created process.
- [x] D — Contrôler les rapports et les images ; examiner un échantillon visuel identifié, sans prétendre revoir toutes les vidéos. / Check reports and images; review an identified visual sample without claiming full video review.
- [x] E — Documenter le bilan FR/EN avec images, mettre à jour les cases selon les preuves et publier sur GitHub. / Document FR/EN results with images, update checkboxes from evidence and publish on GitHub.

Aucune reprise silencieuse. Toute nouvelle tentative doit avoir son propre dossier et conserver le premier résultat.
No silent retry. Each new attempt must have its own folder and retain the first result.
Les outils sans contexte, les autres postes, les causes des réductions et les validations physiques restent ouverts.
Tools without context, other computers, minimization causes and physical validation remain open.

Bilan : 24 scénarios réussis dès la première tentative ; 24 séances fermées ; 1 322 images vérifiées automatiquement et par empreinte.
Results: 24 scenarios passed on the first attempt; 24 sessions closed; 1,322 images checked automatically and by hash.
Un échantillon de 24 images est examiné visuellement et publié dans [l’atelier 86](docs/construction/86-scenarios-par-capture.md).
A sample of 24 images is visually reviewed and published in [workshop 86](docs/en/construction/86-scenarios-par-capture.md).
Aucun refus de fenêtre observé ; préparation initiale explicite du banc, sans reprise après échec. Modèle alpha.33 inchangé.
No window rejection observed; explicit initial fixture preparation, without retry after failure. Alpha.33 model unchanged.
La revue complète des vidéos, les validations physiques, l’essai débutant et les vérifications ouvertes de VIS-81.13 restent à faire.
Full video review, physical validation, beginner testing and the remaining open VIS-81.13 checks are still outstanding.

#### Fusion de VIS-81.14 / VIS-81.14 merge

- [x] Fusionner la [PR #49](https://github.com/steveprudhomme/sw233-flightgear/pull/49) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #49 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 2 janvier 2027 : `629710b`. Le bilan des 24 scénarios est intégré. Aucun nouvel essai FlightGear n’est revendiqué pour cette fusion.
Merge on 2 January 2027: `629710b`. The 24-scenario results are integrated. No new FlightGear test is claimed for this merge.
Les outils sans contexte, les autres postes et plateformes, les causes des réductions et l’attribution des anciens refus restent ouverts.
Tools without context, other computers and platforms, minimization causes and attribution of earlier rejections remain open.
La revue vidéo complète, les validations physiques et l’essai débutant restent à faire.
Full video review, physical validation and beginner testing remain outstanding.
Version de l’appareil inchangée : **0.1.0-alpha.33**. / Aircraft version unchanged: **0.1.0-alpha.33**.

### VIS-81.15 — Protéger les outils autonomes / Protect standalone tools

- [x] A — Définir un raccord explicite au processus, au port et à l’identifiant de séance ; refuser une capture sans raccord. / Define explicit process, port and session binding; reject captures without binding.
- [x] B — Ajouter les options communes aux outils autonomes ; conserver le contexte hérité du lanceur et les séances déjà liées. / Add shared options to standalone tools; preserve inherited launcher context and already-bound sessions.
- [x] C — Tester les paramètres manquants, les destinations étrangères et les réductions ; préserver le diagnostic brut. / Test missing parameters, foreign destinations and minimization; preserve raw diagnostics.
- [x] D — Vérifier des commandes autonomes dans FlightGear, conserver les refus et fermer les séances créées pour les essais. / Check standalone commands in FlightGear, retain rejections and close sessions created for testing.
- [x] E — Documenter les commandes FR/EN avec images, mettre à jour le bilan et publier sur GitHub. / Document FR/EN commands with images, update results and publish on GitHub.

L’outil autonome ne ferme ni ne restaure la séance fournie par l’utilisateur. Le banc ferme uniquement les processus créés pour ses essais.
The standalone tool neither closes nor restores the user-provided session. The fixture closes only processes created for its tests.
Les autres postes et plateformes, les causes des réductions et les validations physiques restent ouverts.
Other computers and platforms, minimization causes and physical validation remain open.

Bilan : 30 commandes protégées ; 224 tests automatisés réussis et aide des 30 commandes vérifiée.
Results: 30 commands protected; 224 automated tests passed and help checked for all 30 commands.
Trois séances FlightGear fermées ; 36 images contrôlées, dont deux examinées visuellement. Premier refus PNG conservé, nouvel essai distinct réussi.
Three FlightGear sessions closed; 36 images checked, including two visually reviewed. First PNG rejection retained; separate new test passed.
Le refus après réduction volontaire et la compatibilité avec le contexte hérité sont vérifiés.
Rejection after deliberate minimization and inherited-context compatibility are verified.
Le travail « outils sans contexte » des bilans précédents est couvert par ce lot : un raccord est désormais obligatoire.
The earlier “tools without context” work is covered by this batch: binding is now required.
Voir [l’atelier 87](docs/construction/87-captures-autonomes.md) / See [workshop 87](docs/en/construction/87-captures-autonomes.md).

- [x] Vérifier toute la matrice des 30 commandes autonomes dans FlightGear. / Check the full 30-command standalone matrix in FlightGear.
- [ ] Vérifier d’autres postes et plateformes ; expliquer les réductions non provoquées. / Check other computers and platforms; explain unprompted minimization.
- [ ] Effectuer l’essai débutant, la revue vidéo complète et les validations physiques encore ouvertes. / Complete beginner testing, full video review and outstanding physical validation.

Modèle et version de l’appareil inchangés : 0.1.0-alpha.33. Aucune nouvelle publication de l’appareil dans ce lot.
Aircraft model and version unchanged: 0.1.0-alpha.33. No new aircraft release in this batch.

#### Fusion de VIS-81.15 / VIS-81.15 merge

- [x] Fusionner la [PR #50](https://github.com/steveprudhomme/sw233-flightgear/pull/50) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #50 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 2 janvier 2027 : `de34c6b`. La protection des 30 commandes autonomes est intégrée.
Merge on 2 January 2027: `de34c6b`. Protection for the 30 standalone commands is integrated.
Les trois cases de vérification ci-dessus restent ouvertes. L’attribution des anciens refus reste aussi à établir.
The three verification checkboxes above remain open. Attribution of earlier rejections also remains outstanding.
Aucun nouvel essai FlightGear pour cette fusion. Version de l’appareil inchangée : **0.1.0-alpha.33**.
No new FlightGear test for this merge. Aircraft version unchanged: **0.1.0-alpha.33**.


### VIS-81.16 — Vérifier les 30 commandes autonomes / Verify 30 standalone commands

- [x] A — Préparer la matrice des 30 commandes et leurs paramètres ; distinguer images, rapports numériques et essais de pente. / Prepare the 30-command matrix and arguments; distinguish images, numeric reports and slope tests.
- [x] B — Créer des séances isolées avec PID, port et identifiant explicites ; retirer le contexte hérité des commandes. / Create isolated sessions with explicit PID, port and identifier; remove inherited context from commands.
- [x] C — Exécuter les commandes, conserver chaque tentative et chaque refus, puis fermer tous les processus créés. / Run commands, retain every attempt and rejection, then close all created processes.
- [x] D — Contrôler les rapports et les images ; publier un échantillon visuel identifié sans prétendre revoir toutes les vidéos. / Check reports and images; publish an identified visual sample without claiming full video review.
- [x] E — Documenter le bilan FR/EN, mettre à jour les cases selon les preuves et publier sur GitHub. / Document FR/EN results, update checkboxes from evidence and publish on GitHub.

Le banc prépare explicitement sa fenêtre avant chaque commande. Aucune restauration automatique pendant une commande ; aucune reprise silencieuse.
The fixture explicitly prepares its window before each command. No automatic restoration during a command; no silent retry.
Les autres plateformes, les causes des réductions, l’essai débutant et les validations physiques restent ouverts.
Other platforms, minimization causes, beginner testing and physical validation remain open.

Bilan : 30 commandes exécutées ; 28 réussites initiales et deux nouveaux essais réussis. Les deux échecs restent conservés.
Results: 30 commands executed; 28 initial passes and two successful new tests. Both failures remain retained.
Les 32 séances du paquet courant sont fermées. 1366 images contrôlées, six examinées visuellement ; 24 comparaisons numériques du pneu réussies.
All 32 current-package sessions are closed. 1366 images checked, six visually reviewed; 24 tyre numeric comparisons passed.
Préparation sur ancien paquet interrompue et archivée ; paquet courant reconstruit au commit 4f81a16, 66 fichiers vérifiés.
Preparation with an older package interrupted and archived; current package rebuilt at commit 4f81a16, 66 files checked.
Voir [l’atelier 88](docs/construction/88-matrice-autonome.md) / See [workshop 88](docs/en/construction/88-matrice-autonome.md).

- [x] Reprendre le cadrage de la roue d’aile coupée au bas de l’image dans wingtip_bench. / Correct the wing-tip wheel framing cropped at the bottom in wingtip_bench.
- [ ] Vérifier la disponibilité du réglage vsync de glass_bench sur les autres installations. / Check glass_bench vsync setting availability on other installations.
- [ ] Vérifier les variantes restantes, les autres postes et plateformes ; expliquer les réductions et les anciens refus. / Check remaining variants, other computers and platforms; explain minimization and earlier rejections.
- [ ] Effectuer la revue vidéo complète, l’essai débutant et les validations physiques. / Complete full video review, beginner testing and physical validation.

Version alpha.33 inchangée ; aucun code de production modifié. / Alpha.33 unchanged; no production code modified.

#### Fusion de VIS-81.16 / VIS-81.16 merge

- [x] Fusionner la [PR #51](https://github.com/steveprudhomme/sw233-flightgear/pull/51) après quatre contrôles GitHub réussis sous Python 3.11 et 3.13. / Merge PR #51 after four successful GitHub checks with Python 3.11 and 3.13.

Fusion du 2 janvier 2027 : `9c90d8c`. Le bilan des 30 commandes autonomes est intégré.
Merge on 2 January 2027: `9c90d8c`. Results for the 30 standalone commands are integrated.
Les quatre cases de vérification ci-dessus restent ouvertes. Les échecs archivés restent conservés.
The four verification checkboxes above remain open. Archived failures remain retained.
Aucun nouvel essai FlightGear pour cette fusion. Version de l’appareil inchangée : **0.1.0-alpha.33**.
No new FlightGear test for this merge. Aircraft version unchanged: **0.1.0-alpha.33**.

### VIS-81.17 — Cadrer les deux roues d’aile / Frame both wing-tip wheels

- [x] A — Relever les positions des roues et les paramètres de caméra ; conserver les images précédentes. / Check wheel positions and camera settings; retain previous images.
- [x] B — Ajuster les deux vues pour montrer chaque roue et son support avec une marge. / Adjust both views to show each wheel and its support with a margin.
- [x] C — Exécuter la commande autonome dans FlightGear ; examiner les deux images et fermer les séances créées. / Run the standalone command in FlightGear; review both images and close created sessions.
- [x] D — Documenter la comparaison FR/EN, mettre à jour les vérifications et publier sur GitHub. / Document the FR/EN comparison, update checks and publish on GitHub.

Cette correction porte sur la caméra. Les dimensions et les contacts physiques des roues restent hors de cette validation.
This correction concerns the camera. Wheel dimensions and physical contact remain outside this validation.

Bilan : deux roues et leurs supports entièrement cadrés dans FlightGear 2024.1.7, à 1280 × 720 pixels. Une séance créée et fermée.
Results: both wheels and brackets fully framed in FlightGear 2024.1.7 at 1280 × 720 pixels. One session created and closed.
Quatre images avant/après contrôlées ; 25 tests ciblés réussis. Aucune géométrie modifiée ; alpha.33 inchangée.
Four before/after images checked; 25 targeted tests passed. No geometry changed; alpha.33 unchanged.
Voir [l’atelier 89](docs/construction/89-cadrage-roues-aile.md) / See [workshop 89](docs/en/construction/89-cadrage-roues-aile.md).

- [ ] Vérifier les autres formats d’écran et plateformes. / Check other screen formats and platforms.
- [ ] Poursuivre séparément les validations dimensionnelles et physiques. / Continue dimensional and physical validation separately.

Les autres vérifications ouvertes de VIS-81.16 restent à faire. / Other open VIS-81.16 checks remain outstanding.
