# 56 — Comparer la verrière avant une nouvelle retouche

[English](../en/construction/56-releves-verriere.md)

**But :** comparer les proportions et vérifier les limites du contrôle d’ouverture.
Cette fiche s’adresse aux contributeurs qui comparent le modèle aux plans et aux photos.
Le plan préalable est le commit `aab2f11`. Le modèle reste en **alpha.18** ; aucune pièce n’est déplacée dans ce relevé.

## Choisir le bon dessin

La section E du manuel sépare la porte, la fenêtre arrière, la verrière et les raccords d’aile.
E15, page 149 du PDF, montre la verrière applicable aux appareils 70 et suivants.
E16, page 150, nomme les pièces. Le numéro de série et les transformations de C-FYLP restent à confirmer.

E15 distingue le verre, le cadre inférieur, le montant arrière incliné et les mécanismes de fermeture.
Aucune dimension extérieure de verrière n’est écrite sur ces deux pages.
Les numéros entourés sont des repères de pièces ; ce ne sont pas des mesures.

![E15 : dessin de la verrière, avec vue de dessus, profil et détails des mécanismes.](../images/lot81/manual-e15.png)

## Comparer la forme sans inventer une dimension

La superposition E15 utilise deux coins inférieurs du cadre.
Une échelle uniforme et une rotation les rapprochent des coins du modèle.
La largeur et la hauteur ne sont jamais étirées séparément.
Comme l’échelle vient du modèle, ce calage compare les proportions ; il ne valide pas ses dimensions réelles.
Le tracé bleu représente seulement le vitrage. Le trait noir comprend aussi des pièces de cadre.

![Profil E15 puis superposition bleue du vitrage alpha.18 : courbe proche, différences au sommet et au bord avant.](../images/lot81/survey/e15-canopy-fr.png)

La courbe principale suit assez bien ce dessin avec ce calage.
Le sommet bleu dépasse légèrement près du raccord arrière. Le bord avant du modèle reste plus vertical.
Ces différences ne justifient pas encore un déplacement chiffré : le cadre, le tracé et le calage introduisent des incertitudes.
La photo annotée du mainteneur demande aussi un léger bombé. Il faut conserver cette référence complémentaire.

Les comparaisons A1 et A12 gardent leurs repères antérieurs.
A1 utilise les ailes pour la vue de dessus. A12 utilise les deux centres de roue.
Ces calages indépendants évitent de conclure à partir d’un seul dessin ajusté sur la verrière elle-même.

![Superposition A12 : le vitrage est bleu, la coque rose et les ailes brunes.](../images/lot81/profile/a12-canopy.png)

## Situer le passager arrière

| Repère du modèle | Relevé | Interprétation |
|---|---|---|
| Vitrage central | x de 1,99 à 2,49 m | Sa fin est à 32,8 % de la corde nominale de 1,524 m. |
| Dossier moulé | x de 2,42 à 2,486 m | Proche de la fin du vitrage ; ce sont des dimensions de maquette. |
| Enveloppe du hauban | x de 2,322 à 2,530 m | Le dossier est dans cette plage ; cela ne prouve pas un alignement précis sur la photo. |
| Sommet du vitrage mobile | x = 1,864 m ; z = 0,815 m | Le bombé précède la jonction à x = 1,99 m. |
| Sommet du vitrage central | z = 0,858 m | Il est distinct du sommet du vitrage mobile. |

Les coordonnées sont celles du modèle : x va vers la queue, y vers la droite et z vers le haut.
Les stations de centrage A12 ne donnent pas la position du dossier.
Le repère du pilote arrière est 8,36 pouces derrière le bord d’attaque, soit 0,212344 m.
La demande « aligner avec le hauban » reste un contrôle photographique, pas une nouvelle cote constructeur.

## Contrôler cinq positions dans FlightGear

Le banc archive 30 captures : trois vues, cinq positions et deux états d’affichage des occupants.
Les positions sont 0, 25, 50, 75 et 100 %.
Les tableaux suivants recadrent les captures ; ils ne modifient pas la géométrie affichée.
La valeur « Occupants: 1 » signifie que leur affichage est activé, pas qu’une seule personne est présente.

![Cinq positions de verrière en vue extérieure, sans occupants puis avec les deux occupants.](../images/lot81/native/exterieur-sequence.jpg)

![Cinq positions vues du dessus ; le vitrage central et le passager arrière restent sous la jonction d’aile.](../images/lot81/native/dessus-sequence.jpg)

Les vues retenues montrent les surfaces et les occupants attendus.
Elles ne suffisent pas à certifier tous les dégagements entre les pièces.
La vue intérieure regarde surtout le bord latéral avant ; elle ne valide pas tout l’espace du passager arrière.
VIS-79D reste donc ouvert pour des gros plans ciblés et un contrôle géométrique des contacts.

Les 14 assertions du contrôleur passent, dont le refus en vol et la commande répétée.
Ces assertions imposent les conditions de test ; ce n’est pas une mesure de vol réel.
Les captures imposent ensuite les positions : elles ne mesurent pas la durée du mouvement.
Le [rapport natif](../images/lot81/native/canopy-report.json) conserve les positions, les empreintes et les conditions.
Tous les processus FlightGear de cette séance sont fermés.

## Corriger le banc avant de retenir ses images

Le modèle de vol nul ne fournissait pas les angles JSBSim ni les masses des occupants.
Certaines premières captures perdaient des surfaces ou n’affichaient personne. Elles sont rejetées.
La reprise fixe les quatre angles à zéro et donne deux masses d’affichage de 170 et 150 livres.
Ces valeurs servent seulement au test visuel, sans valider le chargement.
Le contrôleur restaure aussi une propriété absente sans tenter d’écrire une valeur nulle invalide.
Le banc refuse désormais les images trop petites, par exemple une capture de fenêtre minimisée.

## Reproduire les relevés

```powershell
python -m tools.canopy_survey --output build/canopy-survey
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/canopy-a12
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/canopy-a1
```

Pour le banc natif, utiliser une séance SW233 dédiée, avec `--fdm=null` et `--httpd=18289`.
Garder la fenêtre visible, au moins 1000 × 600 pixels. Le dossier de sortie doit être neuf.
Les commandes suivantes préparent les valeurs statiques puis prennent les captures.

```powershell
python -m tools.flightgear tools/canopy-fixtures.nas --port 18289
python -m tools.canopy_bench build/canopy-native --port 18289
```

Fermer la séance après le contrôle. Ne pas appliquer ces valeurs statiques à un vol JSBSim.
Le [rapport de proportions](../images/lot81/survey/canopy-survey.json) conserve les repères et les empreintes.
Le manuel PDF DITA ne comprend pas encore cet atelier Markdown.
