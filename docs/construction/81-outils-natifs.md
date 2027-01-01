# 81 — Vérifier les 22 autres outils dans FlightGear

[English](../en/construction/81-outils-natifs.md) · [Sommaire](README.md) · [Contrôle des images](80-captures-anciennes.md)

**Public :** personnes qui vérifient le modèle et les outils de capture.
**But :** rejouer les anciens scénarios avec FlightGear, puis distinguer les réussites des vérifications ouvertes.
**Prérequis :** FlightGear, ses données et son terrain, le paquet SW233 et l’environnement Python du projet.
Installer les dépendances du projet, dont Pillow et JSBSim, dans cet environnement.

Le plan VIS-81.9 a été commité sous `165a172` avant les modifications.
Le modèle reste en version 0.1.0-alpha.33. Ce lot ne change aucune pièce ni dimension.

## Comprendre le périmètre

L’atelier précédent avait exécuté `airframe_bench` et `capture_preview` dans FlightGear.
Ce lot couvre les 22 autres outils de l’[inventaire](../images/lot119/inventory.json).
Les variantes obliques de pression et de variomètre portent le total à 24 scénarios.
L’altimètre inclut les réglages de pression. Le compas inclut les passages entre les extrémités de son échelle.

Le [lanceur](../../tools/legacy_native_suite.py) démarre une nouvelle séance pour chaque scénario.
Il vérifie son identifiant avant de modifier les propriétés du simulateur.
Il conserve le journal et le rapport, même si l’outil échoue.
Il ferme uniquement ses propres processus, y compris après un dépassement du délai.
Un dossier existant est refusé. Une nouvelle tentative doit utiliser un autre dossier.

Les instruments et les vues statiques utilisent `--fdm=null`, qui désactive le calcul du vol.
Les valeurs initialisées servent à l’affichage. Elles ne constituent pas des mesures physiques.
Les essais de masse et de commandes utilisent JSBSim au sol.
Les deux enregistrements utilisent JSBSim en vol, avec une horloge active.

| Groupe | Outils |
|---|---|
| Instruments et inscriptions | `airspeed_bench`, `altimeter_bench`, `compass_bench`, `panel_bench`, `placard_bench`, `pressure_window_bench`, `radio_bench`, `radio_tuning_bench`, `variometer_bench` |
| Géométrie et présentation | `canopy_bench`, `enclosure_bench`, `finishing_bench`, `root_junction_bench`, `visual_demo`, `visuals_bench` |
| Masse, commandes et interface | `balance_native`, `checklist_bench`, `elevator_bench`, `installation_bench`, `occupants_bench` |
| Séquences en vol | `record_compass`, `record_variometer` |

## Refaire la vérification

Depuis la racine du dépôt :

1. Activer l’environnement Python du projet.
2. Adapter les chemins ci-dessous à votre installation.
3. Choisir un dossier de sortie qui n’existe pas.
4. Lancer la suite.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package D:/SW233-work/vis116/package `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output D:/SW233-work/vis120/replay
```

5. Ouvrir `summary.json` dans le dossier de sortie.
6. Vérifier `passed` et `session_closed` pour chaque scénario.
7. Consulter `tool.log` et `report.json` pour chaque échec.
8. Ouvrir les images du sous-dossier `captures`.
9. Comparer les vues et les valeurs avec le scénario demandé.

La suite continue après l’échec d’un outil. Elle renvoie un code d’échec si au moins un scénario échoue.
Le chargement attend au plus 90 secondes. Chaque outil dispose ensuite de 600 secondes.
Le port local par défaut est `18337`. L’option `--port` permet d’en choisir un autre.
L’option `--only balance_native elevator_bench` limite la suite aux outils indiqués.
Elle ne réduit pas leurs scénarios. Les variantes obliques restent incluses pour les outils concernés.

## Interpréter les preuves

Le contrôle automatique examine le format, le décodage, les dimensions et l’uniformité de chaque image enregistrée.
Il conserve une empreinte SHA-256 pour retrouver les données exactes du fichier.
Cette empreinte identifie un fichier ; elle ne prouve pas que son cadrage est correct.
La revue visuelle porte sur un échantillon indiqué dans le bilan, pas sur chaque image des séquences.

Les journaux et mesures sont conservés avec les résultats.
Les journaux publiés normalisent les fins de ligne et retirent les espaces finaux. Les originaux restent dans les dossiers locaux.
Les images publiées sont une sélection des captures originales. Les séquences complètes restent dans le dossier local des essais.
Les réglages ne sont déclarés restaurés que lorsque le rapport de l’outil le vérifie.
La fermeture de toutes les séances reste un contrôle distinct.

## Résultats du 1 janvier 2027

FlightGear 2024.1.7, Windows, images de 1280 × 720 pixels, modèle 0.1.0-alpha.33.
La suite automatisée passe ses **196 tests**. Les trois nouveaux tests vérifient l’inventaire, l’isolation et la fermeture après délai.
Les contrôles de style, de sources et de traductions sont aussi exécutés avant publication.

Les 22 outils couvrent 24 scénarios. Les reprises portent le total à 32 séances, toutes fermées.
7 tentatives ont été interrompues par une réponse de 1 × 1 pixel. Leurs rapports et journaux restent conservés.
Les essais retenus réussis contiennent 1793 images contrôlées automatiquement.
Les rapports ne comptent pas les images partielles d’un essai interrompu comme un scénario réussi.

La [matrice complète](../images/lot120/matrix.json) relie chaque scénario à son rapport.
Le tableau indique le dernier essai réussi, lorsqu’il existe.

| Outil ou variante | Résultat technique | Tentative retenue | Images |
|---|---|---|---|
| `airspeed_bench` | Réussi | [attempt1](../images/lot120/attempt1/airspeed_bench/report.json) | 4 |
| `altimeter_bench` | Réussi | [attempt1](../images/lot120/attempt1/altimeter_bench/report.json) | 8 |
| `balance_native` | Réussi | [attempt2](../images/lot120/attempt2/balance_native/report.json) | 3 |
| `canopy_bench` | Réussi | [attempt1](../images/lot120/attempt1/canopy_bench/report.json) | 30 |
| `checklist_bench` | Réussi | [attempt3](../images/lot120/attempt3/checklist_bench/report.json) | 10 |
| `compass_bench` | Réussi | [attempt1](../images/lot120/attempt1/compass_bench/report.json) | 24 |
| `elevator_bench` | Réussi | [attempt2](../images/lot120/attempt2/elevator_bench/report.json) | 3 |
| `enclosure_bench` | Réussi | [attempt1](../images/lot120/attempt1/enclosure_bench/report.json) | 5 |
| `finishing_bench` | Réussi | [attempt1](../images/lot120/attempt1/finishing_bench/report.json) | 6 |
| `installation_bench` | Réussi | [attempt1](../images/lot120/attempt1/installation_bench/report.json) | 2 |
| `occupants_bench` | Réussi | [attempt1](../images/lot120/attempt1/occupants_bench/report.json) | 8 |
| `panel_bench` | Réussi | [attempt1](../images/lot120/attempt1/panel_bench/report.json) | 2 |
| `placard_bench` | Réussi | [attempt1](../images/lot120/attempt1/placard_bench/report.json) | 6 |
| `pressure_window_bench` | Réussi | [attempt1](../images/lot120/attempt1/pressure_window_bench/report.json) | 8 |
| `pressure_window_bench-oblique` | Réussi | [attempt1](../images/lot120/attempt1/pressure_window_bench-oblique/report.json) | 8 |
| `radio_bench` | Réussi | [attempt1](../images/lot120/attempt1/radio_bench/report.json) | 4 |
| `radio_tuning_bench` | Réussi | [attempt1](../images/lot120/attempt1/radio_tuning_bench/report.json) | 13 |
| `record_compass` | Réussi | [attempt1](../images/lot120/attempt1/record_compass/report.json) | 785 |
| `record_variometer` | Réussi | [attempt2](../images/lot120/attempt2/record_variometer/report.json) | 600 |
| `root_junction_bench` | Réussi | [attempt1](../images/lot120/attempt1/root_junction_bench/report.json) | 20 |
| `variometer_bench` | Réussi | [attempt2](../images/lot120/attempt2/variometer_bench/report.json) | 7 |
| `variometer_bench-oblique` | Réussi | [attempt2](../images/lot120/attempt2/variometer_bench-oblique/report.json) | 7 |
| `visual_demo` | Réussi | [attempt2](../images/lot120/attempt2/visual_demo/report.json) | 224 |
| `visuals_bench` | Réussi | [attempt1](../images/lot120/attempt1/visuals_bench/report.json) | 6 |

La [sélection examinée](../images/lot120/selection.json) contient 83 images originales, publiées sans retouche.
Pour les outils statiques, l’échantillon contient la première, la médiane et la dernière image selon le nom du fichier.
Les six vues d’occupants et de livrée de `visuals_bench` sont toutes examinées.
Chaque phase des enregistrements en vol et chaque scène de la démonstration fournit une image médiane.
Cet échantillon permet de repérer un mauvais cadrage. Il ne remplace pas une revue image par image de toutes les séquences.
Les données complètes restent dans `D:/SW233-work/vis120/attempt*` sur le poste d’essai.
Les rapports publiés listent aussi les empreintes d’images conservées seulement dans ces dossiers locaux.

![Jonction gauche : panneau gris, ouverture ronde et cadre de verrière visibles.](../images/lot120/attempt1/root_junction_bench/captures/racine-gauche-equipage-1-ouvert-1.png)

Jonction gauche : panneau gris, ouverture ronde et cadre de verrière visibles.

![Profondeur relevée dans la vue arrière du modèle.](../images/lot120/attempt2/elevator_bench/captures/haut.jpg)

Profondeur relevée dans la vue arrière du modèle.

![Compas en fin de séquence : indication proche du cap magnétique de 330 degrés.](../images/lot120/attempt1/record_compass/captures/0784.jpg)

Compas en fin de séquence : indication proche du cap magnétique de 330 degrés.

![Variomètre en fin de descente, spoilers sortis.](../images/lot120/attempt2/record_variometer/captures/0599.jpg)

Variomètre en fin de descente, spoilers sortis.

## Défaut visuel encore ouvert

La scène « Poste arrière — tenue et harnais » de `visual_demo` montre surtout l’aile, le cadre et le ciel.
Le siège et le harnais attendus ne sont pas visibles dans l’image médiane `0176.jpg`.
La scène latérale `0144.jpg` ne permet pas non plus de confirmer clairement la position des spoilers.
Le script se termine et restaure ses réglages, mais ces cadrages restent à corriger puis à rejouer.
La réussite technique des 24 scénarios ne vaut donc pas une validation visuelle complète des 22 outils.

![Vue attendue du poste arrière : l’image montre l’aile, le cadre et le ciel ; le siège est hors champ.](../images/lot120/attempt2/visual_demo/captures/0176.jpg)

Image conservée comme preuve du défaut de cadrage. Elle n’est pas présentée comme une vue validée du poste arrière.

## Lire les mesures sans dépasser leur portée

Consulter les mesures du [compas en vol](../images/lot120/attempt1/record_compass/captures/vol.csv) et du [variomètre en vol](../images/lot120/attempt2/record_variometer/captures/vol.csv).

Les trois chargements donnent 970, 790 et 970 lb. Leur centre de gravité correspond aux calculs du modèle installé.
Ces valeurs ne valident pas l’enveloppe de centrage du planeur réel.
La profondeur atteint environ −23°, 0° et +23°, selon les commandes de cet essai.
Ce contrôle compare la commande avec le modèle ; il ne certifie pas les angles du manuel.

Le compas termine sa séquence en phase 5. Le dernier écart entre cap magnétique et cap indiqué est inférieur à 0,1°.
Les images montrent aussi le retard du compas pendant les virages.
Les essais radio vérifient l’affichage et les pas de fréquence, sans tester l’audio ni une liaison réseau.

Les rapports de pression, de radio et de finition confirment leurs restaurations de réglages.
Les autres outils ne disposent pas tous d’une vérification complète après restauration.
Le lanceur ferme leurs séances dédiées ; il ne transforme pas cette fermeture en preuve de restauration.

## Dépannage

| Symptôme | Action |
|---|---|
| Capture de 1 × 1 pixel refusée | Conserver le dossier et le journal. Refaire l’essai dans un nouveau dossier. |
| Port occupé | Choisir un autre port avec `--port`. |
| Module Python absent | Activer l’environnement du projet et installer ses dépendances. |
| Délai dépassé | Lire les journaux et conserver les mesures partielles. |
| Image lisible, mais mauvais cadrage | Garder la validation visuelle ouverte et corriger la vue dans un lot distinct. |

La cause des réponses intermittentes de 1 × 1 pixel reste inconnue.
Ce lot ne certifie pas les dimensions, la variante réelle, le clavier physique, le treuillage complet ou le vol remorqué.
L’essai avec un lecteur débutant et l’audit d’accessibilité restent ouverts.
