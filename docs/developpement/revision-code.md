# Réviser le code et ses commentaires / Review code and comments

**Public :** personnes qui contribuent au projet. **But :** suivre une révision complète, par petits lots vérifiables.
**Audience:** project contributors. **Goal:** track a complete review in small, verifiable batches.

## Ordre de travail / Work order

1. Vérifier les unités, les axes et les contacts. / Check units, axes and contacts.
2. Examiner les animations et leurs changements d’état. / Review animations and state transitions.
3. Revoir la construction des pièces et les recettes. / Review geometry generation and workbook recipes.
4. Vérifier les outils, les erreurs et la fermeture des séances. / Check tools, errors and session cleanup.
5. Relire les tests et vérifier leur utilité. / Review tests and their relevance.

Pour chaque lot, expliquer les entrées, les sorties, les unités et les raisons des choix dans les deux langues.
For each batch, explain inputs, outputs, units and design reasons in both languages.

Citer le manuel pour les cotes disponibles. Nommer toute estimation et sa limite.
Cite the manual for available dimensions. Identify each estimate and its limitations.

Synchroniser les blocs du tutoriel après toute modification de leur code source.
Synchronize workbook blocks after any change to their source code.

Un commentaire doit aider à comprendre une décision ou une opération. Garder les deux versions voisines.
A comment should explain a decision or operation. Keep both language versions together.

**État :** inventaire seulement. Une ligne ci-dessous ne signifie pas que le fichier a été révisé.
**Status:** inventory only. A listed file has not necessarily been reviewed.

## Calcul du vol et animations / Flight calculations and animations

| Fichier / File | Lignes / Lines | État / Status |
|---|---:|---|
| [src/SW233/Nasal/canopy.nas](../../src/SW233/Nasal/canopy.nas) | 59 | À réviser / Pending |
| [src/SW233/Nasal/gear.nas](../../src/SW233/Nasal/gear.nas) | 84 | À réviser / Pending |
| [src/SW233/Nasal/language.nas](../../src/SW233/Nasal/language.nas) | 76 | À réviser / Pending |
| [src/SW233/Nasal/occupants.nas](../../src/SW233/Nasal/occupants.nas) | 40 | À réviser / Pending |
| [src/SW233/Nasal/radio.nas](../../src/SW233/Nasal/radio.nas) | 20 | À réviser / Pending |
| [src/SW233/sw233.xml](../../src/SW233/sw233.xml) | 398 | À réviser / Pending |

## Construction et outils / Build and support tools

| Fichier / File | Lignes / Lines | État / Status |
|---|---:|---|
| [tools/__init__.py](../../tools/__init__.py) | 1 | À réviser / Pending |
| [tools/airframe_bench.py](../../tools/airframe_bench.py) | 127 | À réviser / Pending |
| [tools/airframe_geometry.py](../../tools/airframe_geometry.py) | 421 | À réviser / Pending |
| [tools/airspeed_bench.py](../../tools/airspeed_bench.py) | 81 | À réviser / Pending |
| [tools/altimeter_bench.py](../../tools/altimeter_bench.py) | 122 | À réviser / Pending |
| [tools/annotate.py](../../tools/annotate.py) | 61 | À réviser / Pending |
| [tools/balance.py](../../tools/balance.py) | 141 | À réviser / Pending |
| [tools/balance_native.py](../../tools/balance_native.py) | 65 | À réviser / Pending |
| [tools/canopy_bench.py](../../tools/canopy_bench.py) | 70 | À réviser / Pending |
| [tools/capture_preview.py](../../tools/capture_preview.py) | 54 | À réviser / Pending |
| [tools/check.py](../../tools/check.py) | 95 | Révisé CODE-01D / Reviewed CODE-01D |
| [tools/check_workbook.py](../../tools/check_workbook.py) | 83 | Révisé CODE-01F / Reviewed CODE-01F |
| [tools/checklist_bench.py](../../tools/checklist_bench.py) | 173 | À réviser / Pending |
| [tools/cockpit.py](../../tools/cockpit.py) | 148 | À réviser / Pending |
| [tools/cockpit_survey.py](../../tools/cockpit_survey.py) | 50 | À réviser / Pending |
| [tools/compass_bench.py](../../tools/compass_bench.py) | 84 | À réviser / Pending |
| [tools/compass_report.py](../../tools/compass_report.py) | 171 | À réviser / Pending |
| [tools/crew.py](../../tools/crew.py) | 777 | À réviser / Pending |
| [tools/dimension_audit.py](../../tools/dimension_audit.py) | 75 | À réviser / Pending |
| [tools/elevator_bench.py](../../tools/elevator_bench.py) | 68 | À réviser / Pending |
| [tools/enclosure_bench.py](../../tools/enclosure_bench.py) | 63 | À réviser / Pending |
| [tools/finishing_bench.py](../../tools/finishing_bench.py) | 92 | À réviser / Pending |
| [tools/finishing_gallery.py](../../tools/finishing_gallery.py) | 72 | À réviser / Pending |
| [tools/flightgear.py](../../tools/flightgear.py) | 24 | À réviser / Pending |
| [tools/glass_bench.py](../../tools/glass_bench.py) | 173 | À réviser / Pending |
| [tools/glide.py](../../tools/glide.py) | 95 | À réviser / Pending |
| [tools/ground_bench.py](../../tools/ground_bench.py) | 145 | Révisé CODE-01A / Reviewed CODE-01A |
| [tools/installation_bench.py](../../tools/installation_bench.py) | 73 | À réviser / Pending |
| [tools/launch.py](../../tools/launch.py) | 199 | Révisé CODE-01C / Reviewed CODE-01C |
| [tools/livery.py](../../tools/livery.py) | 415 | À réviser / Pending |
| [tools/maneuvers.py](../../tools/maneuvers.py) | 92 | À réviser / Pending |
| [tools/occupants_bench.py](../../tools/occupants_bench.py) | 64 | À réviser / Pending |
| [tools/occupants_precision.py](../../tools/occupants_precision.py) | 45 | À réviser / Pending |
| [tools/package.py](../../tools/package.py) | 148 | Révisé CODE-01E / Reviewed CODE-01E |
| [tools/panel.py](../../tools/panel.py) | 289 | À réviser / Pending |
| [tools/panel_bench.py](../../tools/panel_bench.py) | 59 | À réviser / Pending |
| [tools/parts_atlas.py](../../tools/parts_atlas.py) | 134 | À réviser / Pending |
| [tools/placard_bench.py](../../tools/placard_bench.py) | 70 | À réviser / Pending |
| [tools/pressure_window_bench.py](../../tools/pressure_window_bench.py) | 82 | À réviser / Pending |
| [tools/proportions.py](../../tools/proportions.py) | 95 | À réviser / Pending |
| [tools/radio_bench.py](../../tools/radio_bench.py) | 73 | À réviser / Pending |
| [tools/radio_tuning_bench.py](../../tools/radio_tuning_bench.py) | 93 | À réviser / Pending |
| [tools/record_compass.py](../../tools/record_compass.py) | 69 | À réviser / Pending |
| [tools/record_variometer.py](../../tools/record_variometer.py) | 56 | À réviser / Pending |
| [tools/reference_bench.py](../../tools/reference_bench.py) | 57 | À réviser / Pending |
| [tools/reference_frames.py](../../tools/reference_frames.py) | 86 | À réviser / Pending |
| [tools/reference_survey.py](../../tools/reference_survey.py) | 104 | À réviser / Pending |
| [tools/rolling_bench.py](../../tools/rolling_bench.py) | 168 | À réviser / Pending |
| [tools/rolling_session.py](../../tools/rolling_session.py) | 147 | Révisé CODE-01B / Reviewed CODE-01B |
| [tools/root_junction_bench.py](../../tools/root_junction_bench.py) | 77 | À réviser / Pending |
| [tools/scenery.py](../../tools/scenery.py) | 53 | À réviser / Pending |
| [tools/slope_bench.py](../../tools/slope_bench.py) | 169 | À réviser / Pending |
| [tools/slope_scene.py](../../tools/slope_scene.py) | 72 | À réviser / Pending |
| [tools/tire_bench.py](../../tools/tire_bench.py) | 58 | À réviser / Pending |
| [tools/variometer_bench.py](../../tools/variometer_bench.py) | 85 | À réviser / Pending |
| [tools/variometer_report.py](../../tools/variometer_report.py) | 128 | À réviser / Pending |
| [tools/versioning.py](../../tools/versioning.py) | 28 | À réviser / Pending |
| [tools/video.py](../../tools/video.py) | 160 | À réviser / Pending |
| [tools/visual_demo.py](../../tools/visual_demo.py) | 133 | À réviser / Pending |
| [tools/visuals_bench.py](../../tools/visuals_bench.py) | 166 | À réviser / Pending |
| [tools/wingtip_bench.py](../../tools/wingtip_bench.py) | 63 | À réviser / Pending |
| [tools/canopy-tests.nas](../../tools/canopy-tests.nas) | 19 | À réviser / Pending |
| [tools/compass-turn.nas](../../tools/compass-turn.nas) | 81 | À réviser / Pending |
| [tools/native-demo.nas](../../tools/native-demo.nas) | 85 | À réviser / Pending |
| [tools/variometer-flight.nas](../../tools/variometer-flight.nas) | 72 | À réviser / Pending |

## Vérifications / Tests

| Fichier / File | Lignes / Lines | État / Status |
|---|---:|---|
| [tests/test_balance.py](../../tests/test_balance.py) | 33 | À réviser / Pending |
| [tests/test_canopy.py](../../tests/test_canopy.py) | 57 | À réviser / Pending |
| [tests/test_checklist_languages.py](../../tests/test_checklist_languages.py) | 24 | À réviser / Pending |
| [tests/test_crew_visuals.py](../../tests/test_crew_visuals.py) | 322 | À réviser / Pending |
| [tests/test_dimensions.py](../../tests/test_dimensions.py) | 24 | À réviser / Pending |
| [tests/test_elevator.py](../../tests/test_elevator.py) | 36 | À réviser / Pending |
| [tests/test_enclosure.py](../../tests/test_enclosure.py) | 103 | À réviser / Pending |
| [tests/test_fdm.py](../../tests/test_fdm.py) | 70 | À réviser / Pending |
| [tests/test_glass_bench.py](../../tests/test_glass_bench.py) | 132 | À réviser / Pending |
| [tests/test_ground.py](../../tests/test_ground.py) | 50 | À réviser / Pending |
| [tests/test_launch.py](../../tests/test_launch.py) | 69 | À réviser / Pending |
| [tests/test_livery_surfaces.py](../../tests/test_livery_surfaces.py) | 261 | À réviser / Pending |
| [tests/test_occupants.py](../../tests/test_occupants.py) | 20 | À réviser / Pending |
| [tests/test_package.py](../../tests/test_package.py) | 92 | À réviser / Pending |
| [tests/test_preview.py](../../tests/test_preview.py) | 48 | À réviser / Pending |
| [tests/test_reference_frames.py](../../tests/test_reference_frames.py) | 22 | À réviser / Pending |
| [tests/test_rolling.py](../../tests/test_rolling.py) | 67 | À réviser / Pending |
| [tests/test_root_junction.py](../../tests/test_root_junction.py) | 51 | À réviser / Pending |
| [tests/test_slope.py](../../tests/test_slope.py) | 31 | À réviser / Pending |
| [tests/test_tire.py](../../tests/test_tire.py) | 33 | À réviser / Pending |
| [tests/test_visual_demo.py](../../tests/test_visual_demo.py) | 111 | À réviser / Pending |
| [tests/test_visual_resources.py](../../tests/test_visual_resources.py) | 82 | À réviser / Pending |
| [tests/test_wingtips.py](../../tests/test_wingtips.py) | 42 | À réviser / Pending |
| [tests/test_yarn.py](../../tests/test_yarn.py) | 36 | À réviser / Pending |

## Fichiers associés / Related files

Inclure les fichiers XML de configuration et d’animation, les effets, les recettes Markdown et les actions GitHub dans chaque lot concerné.
Include related XML configuration and animation files, effects, Markdown recipes and GitHub actions in each relevant batch.

Les images et les fichiers AC3D produits ne reçoivent pas de commentaires artificiels. Documenter leur recette et leur provenance.
Generated images and AC3D files do not need artificial comments. Document their recipe and provenance.

## Preuves / Evidence

Consigner les fichiers relus, les défauts trouvés, les tests exécutés et le commit de chaque lot.
Record reviewed files, detected defects, executed tests and the commit for each batch.

Première priorité : `tools/ground_bench.py`, dont les conversions et les hypothèses doivent être expliquées.
First priority: `tools/ground_bench.py`, whose conversions and assumptions need explanation.

Documentation : liens et tableau relus ; essai avec le public et audit de la page publiée non réalisés.
Documentation: links and table reviewed; audience testing and published-page audit not performed.

## Lot CODE-01A / CODE-01A batch

Le banc au sol explique maintenant ses unités, ses axes, sa stabilisation et ses limites en français et en anglais.
The ground bench now explains its units, axes, settling phase and limitations in French and English.

Deux défauts corrigés : entrées non valides acceptées et dernier état omis lors d’une durée fractionnaire.
Two defects fixed: invalid inputs were accepted and the last state was omitted for fractional durations.

Vérification : cinq tests ciblés réussis, dont le repos des deux côtés et le déplacement initial.
Validation: five focused tests passed, including rest on both sides and an initial speed impulse.

Commande / Command:

```powershell
python -m unittest discover -s tests -p test_ground.py
```

Les dimensions du modèle restent inchangées. Les conversions sont des identités d’unités, pas des mesures tirées du manuel.
Model dimensions remain unchanged. Conversions are unit identities, not measurements taken from the manual.

Le calcul du dégagement reste limité à un plan horizontal et au maillage sans animation.
Clearance calculation remains limited to a horizontal plane and the unanimated mesh.

## Lot CODE-01B / CODE-01B batch

Le lanceur vérifie l’identifiant de sa séance avant toute commande. Un port libre seul ne suffit pas si un autre processus le prend ensuite.
The launcher checks its session identifier before sending any command. A free port alone is insufficient if another process later claims it.

La fermeture attend la fin du processus créé. Elle force son arrêt seulement si le délai normal expire.
Shutdown waits for the owned process to exit. Forced termination is used only when the normal timeout expires.

Neuf tests ciblés passent : entrées invalides, mesures, succès, erreur, délai dépassé, séance étrangère et arrêt forcé.
Nine focused tests pass: invalid inputs, measurements, success, failure, loading timeout, foreign session and forced termination.

Commande / Command:

```powershell
python -m unittest discover -s tests -p test_rolling.py
```

L’essai FlightGear 2024.1.7 a produit 172 relevés sur trois secondes : 147 avec contact, 25 sans contact, aucun recours au sol de secours.
The FlightGear 2024.1.7 trial produced 172 samples over three seconds: 147 with contact, 25 airborne, with no fallback surface.

![Roue principale sur la surface horizontale à la fin de l’essai / Main wheel on the horizontal surface at the end of the test.](../images/code01b/fin.jpg)

*Capture native de CODE-01B. Le lanceur a fermé sa séance ; aucun processus FlightGear ne restait après le contrôle.*
*Native CODE-01B capture. The launcher closed its session; no FlightGear process remained at the subsequent check.*

Les [relevés natifs](../validation/code01b-natif.json) conservent les mesures. Ce test vérifie le lanceur, pas de nouvelles dimensions.
The [native samples](../validation/code01b-natif.json) preserve the measurements. This test verifies the launcher, not new dimensions.

Les commentaires expliquent les unités, l’horloge monotone et la fermeture en français et en anglais.
Comments explain units, the monotonic clock and shutdown in French and English.

## Lot CODE-01C / CODE-01C batch

Le lanceur explique maintenant ses chemins, dépendances, empreintes et arguments dans les deux langues.
The launcher now explains its paths, dependencies, fingerprints and arguments in both languages.

L’API Python refuse un mode inconnu et un port non entier. Auparavant, un mode inconnu choisissait implicitement le départ en vol.
The Python API rejects an unknown mode and a noninteger port. Previously, an unknown mode implicitly selected an airborne start.

Cinq tests ciblés passent, y compris le déplacement du paquet et le refus d’une texture modifiée ou absente.
Five focused tests pass, including package relocation and rejection of a modified or missing texture.

```powershell
python -m unittest discover -s tests -p test_launch.py
```

Un paquet neuf passe `--check` avec l’installation FlightGear et le décor CYJN présents.
A fresh package passes `--check` with the installed FlightGear data and CYJN scenery.

La [preuve du paquet](../validation/code01c-verification.json) conserve l’empreinte du lanceur testé. Aucune nouvelle séance FlightGear n’a été nécessaire.
The [package evidence](../validation/code01c-verification.json) records the tested launcher's fingerprint. No new FlightGear session was needed.

Les dimensions, les angles et les fichiers de simulation restent inchangés. Les empreintes détectent une différence ; elles ne prouvent pas l’authenticité.
Dimensions, angles and simulation files remain unchanged. Fingerprints detect a difference; they do not establish authenticity.


## Lot CODE-01D / CODE-01D batch

Git pouvait renvoyer un nom accentué sous forme échappée. Le contrôleur cherchait alors un fichier qui n’existait pas.
Git could return an accented filename in escaped form. The checker then looked for a file that did not exist.

Les noms sont maintenant séparés par un caractère NUL et lus en UTF-8. Les commentaires expliquent les limites du contrôle dans les deux langues.
Names are now separated by a NUL character and read as UTF-8. Comments explain the check’s limits in both languages.

Quatre essais avec un index Git temporaire vérifient les accents, les fins de ligne et les fichiers générés suivis ou non suivis.
Four tests with a temporary Git index check accents, final newlines and tracked or untracked generated files.

```powershell
python -m unittest discover -s tests -p test_sources.py -v
python tools/check.py --dco HEAD
```

**Résultat attendu :** quatre essais réussis, sources vérifiées et mention DCO présente dans le commit.
**Expected result:** four passing tests, checked sources and a DCO sign-off in the commit.

En cas d’échec, lire le chemin indiqué. Corriger le fichier ou retirer les fichiers générés du suivi selon le cas.
On failure, read the reported path. Correct the file or remove generated files from tracking as appropriate.

Les six axes et le XML sont contrôlés pour leur structure. Ces contrôles ne valident pas les coefficients de vol ni les dimensions.
The six axes and XML are checked for structure. These checks do not validate flight coefficients or dimensions.

La mention DCO est une déclaration de contribution, pas une signature cryptographique. Aucun fichier de simulation ne change.
The DCO trailer is a contribution statement, not a cryptographic signature. No simulation file changes.


## Lot CODE-01E et I18N-01F / CODE-01E and I18N-01F batch

Le paquet fournit maintenant `LIRE-MOI.txt` et `README.en.txt`. Chaque notice nomme les prérequis, la commande, le résultat et la correction à faire.
The package now provides `LIRE-MOI.txt` and `README.en.txt`. Each notice states prerequisites, the command, expected result and corrective action.

Les deux notices ont la même commande. Elles sont incluses dans le manifeste et protégées contre l’écrasement.
Both notices use the same command. They are included in the manifest and protected against overwriting.

La fabrication explique ses copies, ressources, aperçus et empreintes dans les deux langues. Le modèle ne change pas.
Packaging explains copies, resources, previews and fingerprints in both languages. The model is unchanged.

Onze tests ciblés passent : quatre du paquet, cinq du lanceur et deux de l’aperçu.
Eleven focused tests pass: four packaging tests, five launcher tests and two preview tests.

```powershell
python -m unittest discover -s tests -p test_package.py -v
python -m unittest discover -s tests -p test_launch.py -v
python -m unittest discover -s tests -p test_preview.py -v
```

Un paquet neuf passe le contrôle du lanceur avec l’installation locale. Les [empreintes des notices](../validation/code01e-notices.json) identifient les fichiers vérifiés.
A fresh package passes the launcher check with the local installation. The [notice fingerprints](../validation/code01e-notices.json) identify the verified files.

Le lancement graphique n’a pas été répété pour cette modification de notice. Les messages du lanceur ont ensuite été traduits dans I18N-01G.
Graphical startup was not repeated for this notice change. Launcher messages were subsequently translated in I18N-01G.


## Lot I18N-01G / I18N-01G batch

Les messages propres au lanceur et l’aide de ses options sont affichés en français et en anglais. Les options gardent leurs noms.
Launcher-owned messages and option help are displayed in French and English. Option names are unchanged.

Dans un paquet neuf, l’aide et le contrôle retournent le code 0. Un paquet absent retourne le code 2 avec un message bilingue.
In a fresh package, help and verification return code 0. A missing package returns code 2 with a bilingual message.

Les [sorties enregistrées](../validation/i18n01g-lanceur.json) conservent ces trois contrôles. Les cinq tests du lanceur passent.
The [recorded output](../validation/i18n01g-lanceur.json) preserves these three checks. All five launcher tests pass.

Aucune séance graphique n’a été ouverte. Les erreurs natives de Python, du système et de FlightGear conservent leur langue d’origine.
No graphical session was opened. Native Python, system and FlightGear errors retain their original language.


## Lot CODE-01F / CODE-01F batch

Le reconstructeur vérifie tous les chemins des fragments avant sa première écriture. Il refuse les sorties du dossier d’exercice et les noms Windows non portables.
The reconstructor checks all fragment paths before its first write. It rejects paths outside the practice folder and nonportable Windows names.

Un dossier déjà présent reste intact. Un tutoriel sans recette est refusé. Les fragments suivent l’ordre des pages puis des blocs.
An existing folder remains untouched. Lessons without recipes are rejected. Fragments follow page order, then block order.

Quatre essais ciblés passent. La reconstruction réelle du tutoriel reproduit les sources de l’appareil et les quatre recettes comparées.
Four focused tests pass. The actual workbook rebuild reproduces aircraft sources and the four compared recipes.

```powershell
python -m unittest discover -s tests -p test_workbook.py -v
python -m tools.check_workbook build/exercice-code01f
```

**Avant la commande :** choisir un dossier qui n’existe pas. **Résultat :** « Reconstruction vérifiée ».
**Before running:** choose a folder that does not exist. **Result:** “Reconstruction verified”.

Si un chemin est refusé, corriger le marqueur `atelier-fichier` de la leçon. Si le dossier existe, choisir un nouveau nom.
If a path is rejected, correct the lesson’s `atelier-fichier` marker. If the folder exists, choose a new name.

Les recettes Python restent du code de projet exécuté volontairement ; le contrôle de chemin ne les isole pas.
Python recipes remain deliberately executed project code; path validation does not sandbox them.

La comparaison syntaxique des recettes ignore les commentaires. Leur relecture bilingue reste distincte de la preuve de reconstruction.
Recipe syntax comparison ignores comments. Bilingual comment review remains separate from reconstruction evidence.

Aucune géométrie ni dimension n’a changé ; aucun nouvel essai FlightGear n’a été nécessaire.
No geometry or dimension changed; no new FlightGear trial was needed.
