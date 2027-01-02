# 86 — Vérifier les autres scénarios par capture

[English](../en/construction/86-scenarios-par-capture.md) · [Sommaire](README.md)

**But :** vérifier les anciens outils dans FlightGear avec le contrôle actif avant chaque image.
**Public :** personnes qui vérifient les outils de capture. **Prérequis :** FlightGear, ses données, le paquet SW233 et Python avec les dépendances du projet.

## Comprendre le périmètre

L’atelier 85 a vérifié `airspeed_bench` et `root_junction_bench` avec ce contrôle.
Ce lot reprend les 22 autres outils, dont `airframe_bench` et `capture_preview`.
Les variantes obliques de pression et de variomètre portent le total à 24 scénarios.
Le plan a été commité avant les essais : `92b01fd`.

Chaque scénario crée une séance FlightGear distincte. Le lanceur transmet au seul outil enfant le contexte de capture.
Ce contexte contient le processus, le port local et l’identifiant de séance.
Avant chaque image, l’outil vérifie la fenêtre et l’identité de la séance. Il valide ensuite le contenu reçu.
Le diagnostic brut reste séparé. Aucun outil ne restaure automatiquement une fenêtre après un refus.

## Rejouer un scénario

1. Choisir un dossier de sortie neuf.
2. Adapter les chemins de la commande à votre installation.
3. Exécuter la commande depuis le dépôt.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package "D:/SW233-work/vis116/package" `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output "D:/SW233-work/vis125/replay" `
  --only altimeter_bench
```

4. Lire `report.json` dans le dossier de l’outil.
5. Vérifier `passed`, `capture_context` et `session_closed`.
6. En cas de refus, lire `tool.log` et, s’il existe, `window-rejections.jsonl`.

Une réussite signifie que le scénario a terminé et que ses images passent les contrôles automatiques.
Elle ne certifie pas la fidélité des pièces ou du comportement en vol.
Un échec reste conservé dans son dossier. Toute nouvelle tentative doit avoir un autre dossier.

## Conditions du banc

Le banc prépare explicitement une fenêtre visible avant le contrôle initial. Il consigne l’état précédent dans `fixture_events`.
Cette préparation appartient aux essais ; le lanceur de production ne restaure pas la fenêtre.
Les scènes statiques utilisent un calcul de vol désactivé. Les enregistrements utilisent JSBSim en vol ; certains autres essais l’utilisent au sol.
La fermeture vise uniquement les processus créés par le lanceur.

## Vérifications qui restent ouvertes

La revue complète des vidéos, les validations physiques et l’essai avec un débutant restent distincts de ce lot.
Les autres postes et plateformes, les causes des réductions et les outils lancés sans contexte restent à vérifier.
Le modèle et sa version **0.1.0-alpha.33** ne changent pas.

## Résultats observés

Les 24 scénarios ont réussi dès leur première tentative. Les 24 séances sont fermées ; aucun processus `fgfs` ne restait après les essais.
Les 1 322 images passent la validation automatique et la vérification de leur empreinte SHA-256.
Une empreinte permet de vérifier que le fichier publié correspond au fichier testé.
Aucun refus de fenêtre ni nouvelle tentative n’a été enregistré. La préparation initiale des fenêtres reste consignée ; ce résultat ne résout pas les réductions spontanées.

| Scénario | Images acceptées | Rapport | Image examinée |
|---|---:|---|---|
| `airframe_bench` | 10 | [Rapport airframe_bench](../images/lot125/airframe_bench/report.json) | [Image airframe_bench](../images/lot125/airframe_bench/captures/crew-far.png) |
| `altimeter_bench` | 8 | [Rapport altimeter_bench](../images/lot125/altimeter_bench/report.json) | [Image altimeter_bench](../images/lot125/altimeter_bench/captures/alt-0.jpg) |
| `balance_native` | 3 | [Rapport balance_native](../images/lot125/balance_native/report.json) | [Image balance_native](../images/lot125/balance_native/captures/chargement-140-220.jpg) |
| `canopy_bench` | 30 | [Rapport canopy_bench](../images/lot125/canopy_bench/report.json) | [Image canopy_bench](../images/lot125/canopy_bench/captures/cockpit-equipage-0-000.jpg) |
| `capture_preview` | 1 | [Rapport capture_preview](../images/lot125/capture_preview/report.json) | [Image capture_preview](../images/lot125/capture_preview/captures/exterior.jpg) |
| `checklist_bench` | 10 | [Rapport checklist_bench](../images/lot125/checklist_bench/report.json) | [Image checklist_bench](../images/lot125/checklist_bench/captures/bascule-ouverte-en.jpg) |
| `compass_bench` | 24 | [Rapport compass_bench](../images/lot125/compass_bench/report.json) | [Image compass_bench](../images/lot125/compass_bench/captures/biais-000.jpg) |
| `elevator_bench` | 3 | [Rapport elevator_bench](../images/lot125/elevator_bench/report.json) | [Image elevator_bench](../images/lot125/elevator_bench/captures/bas.jpg) |
| `enclosure_bench` | 5 | [Rapport enclosure_bench](../images/lot125/enclosure_bench/report.json) | [Image enclosure_bench](../images/lot125/enclosure_bench/captures/cockpit.jpg) |
| `finishing_bench` | 6 | [Rapport finishing_bench](../images/lot125/finishing_bench/report.json) | [Image finishing_bench](../images/lot125/finishing_bench/captures/cockpit.png) |
| `installation_bench` | 2 | [Rapport installation_bench](../images/lot125/installation_bench/report.json) | [Image installation_bench](../images/lot125/installation_bench/captures/cockpit.jpg) |
| `occupants_bench` | 8 | [Rapport occupants_bench](../images/lot125/occupants_bench/report.json) | [Image occupants_bench](../images/lot125/occupants_bench/captures/arriere-moins.jpg) |
| `panel_bench` | 2 | [Rapport panel_bench](../images/lot125/panel_bench/report.json) | [Image panel_bench](../images/lot125/panel_bench/captures/heading-010.jpg) |
| `placard_bench` | 6 | [Rapport placard_bench](../images/lot125/placard_bench/report.json) | [Image placard_bench](../images/lot125/placard_bench/captures/en-biais.jpg) |
| `pressure_window_bench` | 8 | [Rapport pressure_window_bench](../images/lot125/pressure_window_bench/report.json) | [Image pressure_window_bench](../images/lot125/pressure_window_bench/captures/pression-28.00.jpg) |
| `radio_bench` | 4 | [Rapport radio_bench](../images/lot125/radio_bench/report.json) | [Image radio_bench](../images/lot125/radio_bench/captures/biais-10.jpg) |
| `radio_tuning_bench` | 13 | [Rapport radio_tuning_bench](../images/lot125/radio_tuning_bench/report.json) | [Image radio_tuning_bench](../images/lot125/radio_tuning_bench/captures/borrow.jpg) |
| `record_compass` | 495 | [Rapport record_compass](../images/lot125/record_compass/report.json) | [Image record_compass](../images/lot125/record_compass/captures/0000.jpg) |
| `record_variometer` | 432 | [Rapport record_variometer](../images/lot125/record_variometer/report.json) | [Image record_variometer](../images/lot125/record_variometer/captures/0000.jpg) |
| `variometer_bench` | 7 | [Rapport variometer_bench](../images/lot125/variometer_bench/report.json) | [Image variometer_bench](../images/lot125/variometer_bench/captures/vario--1000.jpg) |
| `visual_demo` | 224 | [Rapport visual_demo](../images/lot125/visual_demo/report.json) | [Image visual_demo](../images/lot125/visual_demo/captures/0000.jpg) |
| `visuals_bench` | 6 | [Rapport visuals_bench](../images/lot125/visuals_bench/report.json) | [Image visuals_bench](../images/lot125/visuals_bench/captures/both.jpg) |
| `pressure_window_bench-oblique` | 8 | [Rapport pressure_window_bench-oblique](../images/lot125/pressure_window_bench-oblique/report.json) | [Image pressure_window_bench-oblique](../images/lot125/pressure_window_bench-oblique/captures/pression-28.00.jpg) |
| `variometer_bench-oblique` | 7 | [Rapport variometer_bench-oblique](../images/lot125/variometer_bench-oblique/report.json) | [Image variometer_bench-oblique](../images/lot125/variometer_bench-oblique/captures/vario--1000.jpg) |

Les 24 images du tableau ont été examinées visuellement et publiées sans retouche. Cette sélection ne remplace pas une revue complète des séquences.

![Vue extérieure du planeur, ailes et fuselage visibles au-dessus du terrain.](../images/lot125/capture_preview/captures/exterior.jpg)

Figure 1 — Aperçu extérieur obtenu avec le contexte et le contrôle par capture actifs.

![Altimètre vu de biais avec une pression affichée de 28.00 inHg.](../images/lot125/pressure_window_bench-oblique/captures/pression-28.00.jpg)

Figure 2 — Variante oblique de la fenêtre de pression. Le nombre affiché est une entrée de test.

Consulter le [bilan des séances](../images/lot125/summary.json), la [méthode](../images/lot125/method.json) et les [empreintes de la sélection](../images/lot125/selection.json).
Le [banc exécuté](../images/lot125/native_fixture.txt) contient les chemins de ce poste. Adapter ces chemins et choisir une nouvelle sortie avant de le rejouer.
Ce banc appelle aussi les deux outils absents des choix de la commande publique : `airframe_bench` et `capture_preview`.
Les images complètes et les journaux restent dans `D:/SW233-work/vis125/native`.

Ce lot ajoute uniquement des preuves et de la documentation. La suite de 218 tests du code précédent n’a pas été relancée localement.
Les contrôles de sources et des 70 paires FR/EN ont été exécutés pour cette documentation.
