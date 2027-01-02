# 88 — Vérifier les 30 commandes autonomes

[English](../en/construction/88-matrice-autonome.md) · [Sommaire](README.md)

## But et public

Ce guide s’adresse aux personnes qui testent les outils avec Python et FlightGear.
Il vérifie leur lancement autonome avec un PID, un port et un identifiant de séance explicites.
Le PID est le numéro du processus FlightGear. L’identifiant distingue deux séances qui utilisent le même port à des moments différents.
Le plan a été commité avant les essais : `4f81a16`.

## Conditions des essais

Le paquet a été reconstruit depuis le dépôt courant dans un nouveau dossier.
Le banc lance une instance FlightGear par commande, sous Windows, avec une date de jour fixe.
Il retire `SW233_CAPTURE_CONTEXT` de l’environnement de la commande enfant.
La commande reçoit `--capture-pid`, `--capture-session-id` et `--capture-rejections`.
Le banc restaure explicitement sa fenêtre avant le contrôle initial. Il ne la restaure pas pendant la commande.
Chaque refus reste conservé. Une nouvelle tentative doit utiliser un autre dossier.
La fermeture vise uniquement les processus créés pour ces essais.

Les scènes statiques utilisent `--fdm=null`. Les essais de vol et certains essais au sol utilisent JSBSim.
Le contrôle du pneu produit des valeurs numériques, sans image.
Le contrôle des pentes utilise les rampes artificielles du projet, avec un appareil immobile.
La réussite d’une commande ne certifie pas la fidélité physique du modèle.

## Rejouer une commande

1. Prépare une séance dédiée selon [l’atelier 87](87-captures-autonomes.md).
2. Choisis un dossier de sortie neuf.
3. Reprends la commande du rapport de l’outil.
4. Remplace les chemins, le port, le PID et l’identifiant par ceux de ta séance.
5. Lance la commande depuis la racine du dépôt.
6. Vérifie son code de sortie et ses fichiers produits.
7. Ferme ta séance dédiée lorsque les essais sont terminés.

Résultat attendu : un code nul et les fichiers attendus pour cet outil.
En cas de refus, conserve les fichiers partiels et lis le journal avant un nouvel essai.
Le [banc archivé](../images/lot127/native.py.txt) décrit les paramètres exacts de ce poste.
Il contient des chemins locaux à adapter ; ce n’est pas une nouvelle commande publique du projet.

## Limites

Les variantes d’options ne forment pas une matrice exhaustive.
Les autres postes et plateformes, les causes des réductions et l’attribution des anciens refus restent ouverts.
La revue vidéo complète, l’essai débutant et les validations physiques restent séparés.
La version de l’appareil reste **0.1.0-alpha.33**. Aucune nouvelle publication de l’appareil n’est créée.


## Résultats observés

Les 30 commandes ont été exécutées. Vingt-huit ont réussi à la première tentative sur le paquet courant.
Les deux nouvelles tentatives ont réussi, soit 32 séances fermées sur ce paquet.
Les 1366 images passent les contrôles de contenu et d’empreinte SHA-256 ; six captures sont examinées visuellement.
Le pneu a passé ses 24 comparaisons numériques. Les 66 fichiers du paquet correspondent à son manifeste.

Deux échecs sont conservés : installation sur fenêtre réduite, puis transparence sur propriété absente.
Le nouvel essai de transparence ajoute `--prop:bool:/sim/rendering/vsync-enable=false` au démarrage de FlightGear.
Cette propriété déclarée ne prouve pas le réglage réel du pilote graphique.
La préparation initiale utilisait un ancien paquet. Elle a été interrompue et ses processus arrêtés avant la reconstruction.
Ses résultats sont exclus du total courant et restent archivés séparément.

| Commande | Première tentative | Images | Rapport |
|---|---|---:|---|
| `airframe_bench` | Réussite | 10 | [airframe_bench](../images/lot127/current/airframe_bench/report.json) |
| `airspeed_bench` | Réussite | 4 | [airspeed_bench](../images/lot127/current/airspeed_bench/report.json) |
| `altimeter_bench` | Réussite | 8 | [altimeter_bench](../images/lot127/current/altimeter_bench/report.json) |
| `balance_native` | Réussite | 3 | [balance_native](../images/lot127/current/balance_native/report.json) |
| `canopy_bench` | Réussite | 30 | [canopy_bench](../images/lot127/current/canopy_bench/report.json) |
| `capture_preview` | Réussite | 1 | [capture_preview](../images/lot127/current/capture_preview/report.json) |
| `checklist_bench` | Réussite | 10 | [checklist_bench](../images/lot127/current/checklist_bench/report.json) |
| `compass_bench` | Réussite | 24 | [compass_bench](../images/lot127/current/compass_bench/report.json) |
| `elevator_bench` | Réussite | 3 | [elevator_bench](../images/lot127/current/elevator_bench/report.json) |
| `enclosure_bench` | Réussite | 5 | [enclosure_bench](../images/lot127/current/enclosure_bench/report.json) |
| `finishing_bench` | Réussite | 6 | [finishing_bench](../images/lot127/current/finishing_bench/report.json) |
| `installation_bench` | Arrêt conservé | 0 | [installation_bench](../images/lot127/current/installation_bench/report.json) |
| `occupants_bench` | Réussite | 8 | [occupants_bench](../images/lot127/current/occupants_bench/report.json) |
| `panel_bench` | Réussite | 2 | [panel_bench](../images/lot127/current/panel_bench/report.json) |
| `placard_bench` | Réussite | 6 | [placard_bench](../images/lot127/current/placard_bench/report.json) |
| `pressure_window_bench` | Réussite | 8 | [pressure_window_bench](../images/lot127/current/pressure_window_bench/report.json) |
| `radio_bench` | Réussite | 4 | [radio_bench](../images/lot127/current/radio_bench/report.json) |
| `radio_tuning_bench` | Réussite | 13 | [radio_tuning_bench](../images/lot127/current/radio_tuning_bench/report.json) |
| `record_compass` | Réussite | 495 | [record_compass](../images/lot127/current/record_compass/report.json) |
| `record_variometer` | Réussite | 431 | [record_variometer](../images/lot127/current/record_variometer/report.json) |
| `root_junction_bench` | Réussite | 20 | [root_junction_bench](../images/lot127/current/root_junction_bench/report.json) |
| `variometer_bench` | Réussite | 7 | [variometer_bench](../images/lot127/current/variometer_bench/report.json) |
| `visual_demo` | Réussite | 224 | [visual_demo](../images/lot127/current/visual_demo/report.json) |
| `visuals_bench` | Réussite | 6 | [visuals_bench](../images/lot127/current/visuals_bench/report.json) |
| `glass_bench` | Arrêt conservé | 0 | [glass_bench](../images/lot127/current/glass_bench/report.json) |
| `reference_bench` | Réussite | 9 | [reference_bench](../images/lot127/current/reference_bench/report.json) |
| `tire_bench` | Réussite | 0 | [tire_bench](../images/lot127/current/tire_bench/report.json) |
| `wingtip_bench` | Réussite | 2 | [wingtip_bench](../images/lot127/current/wingtip_bench/report.json) |
| `rolling_bench` | Réussite | 1 | [rolling_bench](../images/lot127/current/rolling_bench/report.json) |
| `slope_bench` | Réussite | 6 | [slope_bench](../images/lot127/current/slope_bench/report.json) |

Nouvelles tentatives : [installation_bench](../images/lot127/followup/installation_bench/report.json) (2 images), [glass_bench](../images/lot127/followup/glass_bench/report.json) (18 images).

Preuves complémentaires : [Images et empreintes](../images/lot127/images.json), [Échantillon visuel](../images/lot127/samples.json), [Manifeste du paquet](../images/lot127/package-manifest.json), [Préparation interrompue](../images/lot127/preliminary.json), [Banc des nouveaux essais](../images/lot127/followup.py.txt).

## Échantillon visuel et limites de cadrage

![Vue de dessus avec une grille sur les surfaces.](../images/lot127/samples/airframe_bench.png)

Vue de dessus avec une grille sur les surfaces.

![Vue de dessus de la verrière et des deux occupants.](../images/lot127/samples/canopy_bench.jpg)

Vue de dessus de la verrière et des deux occupants.

![Vue oblique de la verrière et de la jonction des ailes.](../images/lot127/samples/root_junction_bench.png)

Vue oblique de la verrière et de la jonction des ailes.

![Roue d’aile partiellement coupée au bas de l’image.](../images/lot127/samples/wingtip_bench.jpg)

Roue d’aile partiellement coupée au bas de l’image.

![Vue latérale du pneu principal après le relevé de roulage.](../images/lot127/samples/rolling_bench.jpg)

Vue latérale du pneu principal après le relevé de roulage.

![Vue du pneu principal près d’une rampe artificielle.](../images/lot127/samples/slope_bench.jpg)

Vue du pneu principal près d’une rampe artificielle.

Le cadrage de la roue d’aile est corrigé dans [l’atelier 89](89-cadrage-roues-aile.md). Les images de contact restent insuffisantes pour une validation physique globale.
Les ombres, la perspective et les rampes artificielles limitent leur interprétation.
