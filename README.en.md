# Schweizer SGS 2-33 in Royal Canadian Air Cadet colours

[Français](README.md) · English

[French and English guides — translation in progress](docs/i18n/README.md)

Build a documented, testable and increasingly faithful model of the two-seat Schweizer **SGS 2-33** glider.
SW233 is the project name, not the manufacturer’s designation.
The current Air Cadet livery is a goal: older videos show the yellow development livery;
newer captures show the provisional C-FYLP variant.

This is a **free and open-source** project under [GPL-3.0-only](LICENSE.md).
Older FlightGear/JSBSim resources are neither redistributed nor relicensed here.
Versions already distributed under MIT retain their [historical notice](LICENSES/MIT-historical.txt).

Linked historical tutorials and some video annotations remain in French.

## Current status and historical notes

The version being prepared is listed in [VERSION](VERSION); alpha.4 remains unpublished.
Both wing-tip wheels and their contacts have been built; their dimensions remain estimates.
[Workshop35](docs/en/construction/35-roues-aile.md) presents native images, tests and limitations.
The [bilingual code review](docs/developpement/revision-code.md) and [project translation](docs/i18n/README.md) proceed in batches.
The canopy silhouette still requires visual acceptance. Irregular terrain and visible spring deformation have not been validated.

Numbered sections below describe the state reached in each batch.
Their older test counts and versions are historical references, not a report on current code.
See [CHANGELOG (French)](CHANGELOG.md) and [ROADMAP (French)](ROADMAP.md) to follow changes.
Most linked historical tutorials remain in French.

**Visual review after batch40:** the rendering remains too simplified.
Reworking the curves, canopy, wings and livery is a priority in [VIS-05](ROADMAP.md#priorité-actuelle--vis-05--reprise-de-la-fidélité-visuelle).
[Analysis of ten new references](docs/references/analyse-exterieur-lot-01.md).

[First nose, shell and canopy survey, with FlightGear comparisons](docs/construction/23-releves-avant.md).

## Opening the canopy — 0.1.0-alpha.2

The front canopy opens on the ground using **SW233 → Verrière / Canopy** or the red handle.
The checklist displays its state in French and English.
The rear occupant stays beneath the wing. The fixed glazing is clear between the wings.

[Illustrated tutorial26](docs/construction/26-ouverture-verriere.md) ·
[Package and evidence](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.2) ·
[Test report and limits](docs/validation/verriere-lot44.md).

66 tests passed in this batch. The 100-degree travel remains estimated and the rear door remains fixed.
A full reset closes FlightGear on the test machine, including with alpha.1.
Restart the simulator instead of using that command while diagnosis remains pending.

## Dimensions and fuselage — alpha.4 in preparation

The rear upper fuselage is straight. Maximum wing chord is 1.524 m and horizontal-tail span is 2.3622 m, following the supplied manual.
[Illustrated workshop29](docs/construction/29-dimensions-et-fuselage.md) · [Tests and limits](docs/validation/fuselage-lot48.md).
75 tests and 14 native checks passed at this stage.
[Batch51](docs/construction/30-reperes-et-train.md) repositions the visible wheels and documents the unresolved height.
The complete silhouette still requires acceptance.

## Nose and canopy finishing — batch43

A fuller nose, domed upper surface, raised sides and rear fairing extended beneath the wing.
Blue frames, seals, fasteners and a fixed handle were added; the mast and yaw string were joined to the new nose surface.
[Illustrated tutorial25](docs/construction/25-finitions-avant.md) ·
[Package and comparisons](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.1).
63 tests passed in batch43; the canopy was still fixed, and the C-FYLP livery remains provisional.
The resemblance review remains open.

![Batch43 profile in FlightGear](https://github.com/steveprudhomme/sw233-flightgear/releases/download/v0.1.0-alpha.1/apres-nez-profil.png)

## Rebuilding the forward shape — batch42

The nose and front shell use finer cross-sections, a curved windscreen, joined frames and smoother surfaces.
[Workshop24, step by step with each part illustrated](docs/construction/24-formes-avant.md).
[Package and FlightGear comparisons](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/formes-42).
Shapes remained estimated; livery and canopy opening still needed work at that stage.

![Nose and canopy after rebuilding](https://github.com/steveprudhomme/sw233-flightgear/releases/download/formes-42/apres-nez-oblique.png)

## Cockpit realism and further work

The prototype includes a yellow/blue **C-FYLP** livery, two original **CEC St-Jean** occupants,
instrument glass and static sky reflections in FlightGear’s ALS renderer.
Rodolphe Pagé wears blue in front; Roméo Vachon wears green in the rear.
The **SW233** menu can hide the crew or livery. Occupants et centrage still controls the masses.
A UV grid checks wings, tail surfaces and spoilers; the characters use reduced detail at a distance.

**Limits:** provisional livery and missing recent C-FYLP references; artistic faces and proportions;
project badges with no assigned rank. Fictional wings are an option disabled by default.
This batch is not a finished photorealistic reproduction.

[Package, captures and 220-sheet atlas](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/visuals-40) ·
[Glass tutorial](docs/construction/19-realisme.md) · [Livery](docs/construction/20-livree.md) ·
[Crew](docs/construction/21-equipage.md) · [Remaining work](ROADMAP.md).

![C-FYLP prototype in FlightGear](https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/livery-left.jpg)

## Batch40 visual presentation

<video id="visuel40" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/spoilers-open.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/presentation-visuelle-40.mp4"></video>

[▶ Watch the 28-second presentation](https://steveprudhomme.github.io/sw233-flightgear/#visuel40) ·
[MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/presentation-visuelle-40.mp4) ·
[Repeat the checks, from age 10](docs/construction/22-verifications-visuelles.md).

Native FlightGear 2024.1.7 captures show spoilers from outside and inside the cockpit,
the surface grid, instruments and occupants. This is a stationary presentation, without a new flight or sideslip.
The player works in the web version of this README; GitHub provides the playback link.
59 tests and tutorial reconstruction were verified at that stage.

## French / English checklists

Open **SW233 → Checklists / Listes** and choose the language in the same menu.
An open window returns to the first checklist after a language change.
[Illustrated tutorial](docs/construction/05-listes.md#j--ouvrir-et-vérifier-les-listes-bilingues-dans-flightgear).

Accents are preserved in an SW233-specific Canvas window, checked in FlightGear **2024.1.7**.
Four buttons select the checklist mnemonic; **FR / EN** changes language. Initial letters are red.
Eight lists and 24 language switches were checked.
The user confirmed Ctrl+L with the window open and language retention after closing.
The shortcut while the window is closed still requires a physical check for this recipe.
The panel was corrected for **1024 × 600**.
[Illustrated mouse, keyboard and small-window procedure](docs/construction/05-listes.md#l--essayer-avec-la-souris-le-clavier-et-une-petite-fenêtre).

[Step-by-step tutorial with captures](docs/construction/05-listes.md#k--garder-les-accents-avec-une-nouvelle-feuille-de-texte) ·
[Package and evidence](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/checklists-usage-37).

![Checklists with accents in FlightGear](https://github.com/steveprudhomme/sw233-flightgear/releases/download/checklists-usage-37/petite-fenetre-apres-fr.jpg)

## Unobstructed cockpit cards

Landing and safety cards were repositioned to clear the airspeed indicator, in French and English.
[Illustrated before/after tutorial](docs/construction/05-listes.md#i--dégager-les-cartes-cachées-par-lanémomètre).

![French cards in FlightGear](https://github.com/steveprudhomme/sw233-flightgear/releases/download/cartes-degagees-34/fr-compare.jpg)

[Package and evidence for cartes-degagees-34](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/cartes-degagees-34).
These are model positions; static checks used three views, with a close view needed to read the text.

## Historical status: experimental prototype 0.1.0-dev

- Original FlightGear configuration and JSBSim flight dynamics model.
- Six aerodynamic components, controls and spoilers.
- Tapered high wing, struts, tandem canopy, wheel and skid.
- Front cockpit: altimeter, airspeed indicator in mph and variometer; four simulation checklists.
- Provenance documentation, automated tests and contribution checks.

Historical coefficients are **simulation parameters requiring validation**, not manufacturer measurements.
Pneumatic calibration, towing, a reliable spin model and complete FlightGear validation were not yet available.
This project is not a tool for real flight instruction.

[Compare the front cockpit in FlightGear before and after correction](docs/construction/06-peinture.md#comparaison-cockpit):
the radio clears the altimeter edge and the decorative compass appears below the vent.

[Build the raised compass and compare front and oblique views](docs/construction/06-peinture.md#compas-relief).
The glass and reading mark are separate parts;
[the card now displays FlightGear’s compass heading](docs/construction/04-configuration.md#rose-magnetique).

[C-FYLP airspeed indicator: compare the old dial, arcs and four FlightGear trials](docs/construction/07-essais.md#banc-anemometre).

[Altimeter: read both hands and check the pressure setting](docs/construction/07-essais.md#banc-altimetre).

## Variometer: descent and spoilers

<video id="vario" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/rentres.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/variometre-cyjn.mp4"></video>

[▶ Watch 17 seconds](https://steveprudhomme.github.io/sw233-flightgear/#vario) ·
[MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/variometre-cyjn.mp4) ·
[Bench, plots and procedure](docs/construction/07-essais.md#banc-variometre) ·
[Command for manual flight](INSTALL.en.md#start).

## Compass turn test at CYJN

<video id="compas" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/nord.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/compas-en-virage.mp4"></video>

[▶ Watch the 30-second clip](https://steveprudhomme.github.io/sw233-flightgear/#compas) ·
[Open MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/compas-en-virage.mp4) ·
[Repeat the trial with images, plots and CSV](docs/construction/07-essais.md#compas-en-virage).

## Video: flight over Saint-Jean-sur-Richelieu (CYJN)

<video id="film" controls playsinline preload="none" style="max-width:100%" width="960" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.mp4"></video>

**[▶ Watch in the project player · 1 min 23 s](https://steveprudhomme.github.io/sw233-flightgear/#film)** ·
[Download MP4](https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.mp4)

The embedded player is available in this README’s web version. GitHub displays the playback link in the repository.
Native FlightGear 2024.1.4 capture: spoilers extend and retract from the cockpit (14–28 s),
a second cycle is seen from above (29–43 s), then a sideslip from inside and outside (46–73 s).
The inset enlarges the filmed yaw string; β measures the relative wind’s lateral angle in the model.

**To build from scratch:** [eighteen construction sheets and their measurement workbook](docs/en/construction/README.md).

**To get started:** [step-by-step workshop, from age 10](docs/atelier.md) ·
[cockpit and Cadet-livery roadmap](ROADMAP.md) ·
[measurements and procedure](docs/validation.md#capture-flightgear-à-cyjn).

## Quick start

Requirements: FlightGear with JSBSim; Python 3.11+ for checks.

```sh
git clone https://github.com/steveprudhomme/sw233-flightgear.git
cd sw233-flightgear
python -m pip install Pillow==12.0.0
python tools/package.py
fgfs --fg-aircraft=build/Aircraft --aircraft=sw233 --airport=KSFO --altitude=5000 --vc=50 --in-air --disable-ai-traffic
```

Run the last command from the repository root; adapt the `fgfs` path on Windows.
Altitude is in feet above sea level and `--vc` is in knots.
The video above was recorded at CYJN using the validation scenario.
See [INSTALL.en.md](INSTALL.en.md) for the launcher and tests.

## Layout

`src/SW233/` contains editable aircraft sources; `docs/` holds provenance, architecture and validation;
`tests/` contains tests; `tools/` contains checks and packaging tools.
`build/` is generated and ignored by Git.

## Community

[Two external audits and their analysis](docs/references/audits-2026-11-11.md) inform
[the next tasks for discussion](ROADMAP.md#audits-externes).

- [Issues](https://github.com/steveprudhomme/sw233-flightgear/issues): bugs, data and ideas.
- [Pull requests](https://github.com/steveprudhomme/sw233-flightgear/pulls): technical contributions.
- [Contribute](CONTRIBUTING.en.md), [conduct](CODE_OF_CONDUCT.en.md), [maintainers](MAINTAINERS.en.md), [history](CHANGELOG.md).

The first files were written with AI assistance. Their origin and limits are explicit;
human aviation review remains necessary.

[Balance and elevator-authority diagnosis](docs/construction/08-centrage.md): independent calculations,
FlightGear captures and limits of the historical model.

[Coordinates and aerodynamic reference point](docs/construction/09-reperes.md): four experiments distinguish
a coordinate change from a physical change.

### Latest control check

[Tutorial sheet10](docs/construction/10-profondeur.md) explains elevator travel of ±23 degrees,
its construction and FlightGear captures. See the [roadmap](ROADMAP.md) for later batches and acceptance criteria.

## Occupants and balance — 13 November 2026

The **SW233 → Occupants et centrage** menu sets loads on the ground. See [illustrated sheet11](docs/construction/11-occupants.md), including the limits of input validation.

Keyboard update (13 November 2026): Steve entered 200.125 with the top-row number keys; the value was checked in JSBSim. Restoring decimal values was fixed. Use a decimal point. The numeric keypad was reported not to work with Num Lock enabled; follow-up AUD-01d remains open. [Illustrated evidence and limits](docs/construction/11-occupants.md#10-confirmer-la-saisie-et-préserver-les-décimales).

## Installation verified on Windows

The package includes a launcher, licence and manifest. It can be moved to a folder with spaces; startup begins on the ground at CYJN. [Quick guide](INSTALL.en.md) · [Illustrated tutorial](docs/construction/12-installation.md). Python is required. Install FlightGear and scenery separately. Linux validation remains pending.

## Launcher presentation

Package [selecteur-15](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/selecteur-15) adds a native thumbnail and exterior preview. Its description states the experimental status, GPL-3.0-only licence and unfinished final livery. [Illustrated tutorial: create and check the entry](docs/construction/13-selecteur.md). Checked with FlightGear 2024.1.7 on Windows: 21 tests passed; Linux was not validated.

## Corrected cockpit enclosure

The yellow sides now meet the canopy. Frames and the rear junction were rebuilt. [Before/after comparison and method](docs/construction/14-enveloppe.md) · [43 illustrated parts](docs/construction/atlas-pieces.md) · [Package enveloppe-16](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/enveloppe-16). 23 tests passed; shapes and materials remained schematic.

![Cockpit in FlightGear after the enclosure correction](https://github.com/steveprudhomme/sw233-flightgear/releases/download/enveloppe-16/apres-cockpit.jpg)

## Canopy panels and fixed outlines

The windscreen post is inclined and the side glazing is separate. Fixed door outlines complete the shape, with provisional symmetry. [Illustrated sheet15](docs/construction/15-panneaux.md) · [Atlas of 49 objects](docs/construction/atlas-pieces.md) · [Package panneaux-17](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/panneaux-17). 24 tests passed; dimensions were estimates.

![Updated pilot view after the panel changes](https://github.com/steveprudhomme/sw233-flightgear/releases/download/panneaux-17/apres-cockpit.jpg)

## Proportion checks

[Sheet16](docs/construction/16-proportions.md) measures three differences from the three-view drawing. It separates point-selection uncertainty from drawing uncertainty. Geometry remained at panneaux-17: available references did not justify a shift of 30 to 37 cm. The next measurement dossier was tracked under VIS-01d.

[Cockpit dimension references and illustrated form](docs/construction/17-references.md): historical identification of C-FYLP, variants, datum and dimensions still needed before changing the model.

[Prepare cockpit measurements: ten illustrated parts and a downloadable dossier](docs/construction/18-releves.md). These are model dimensions; real measurements remain to be collected.

[Panel finish: textures and native before/after comparison](docs/construction/06-peinture.md#h--finition-du-tableau--vis-01f). Surface improvements; the cockpit remained schematic.

[Panel validation: four readings and the complete cockpit](docs/construction/06-peinture.md#i--validation-finale-du-tableau--16-novembre-2026). [Package with updated preview](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/tableau-22).

[Raised central vent: construction, four parts and native views](docs/construction/02-maillage.md#aérateur--pièces-et-vérification-native).

[Raised airspeed indicator: parts and readings in FlightGear](docs/construction/02-maillage.md#anémomètre--pièces-et-essais-du-relief).

[Raised altimeter: parts and illustrated tests](docs/construction/02-maillage.md#altimètre--pièces-et-vérification-du-relief). Adjustment by horizontal dragging was verified; see the procedure below.

[Set pressure with the mouse: verified gestures and captures](docs/construction/06-peinture.md#j--régler-laltimètre-à-la-souris). Verification is complete; click and drag horizontally.

[Raised variometer: construction and fourteen native readings](docs/construction/06-peinture.md#k--variomètre-en-relief--vérifier-et-comparer). Open ring and four fasteners; estimated dimensions, unchanged dial and calibration. [Download vario-bague-27](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/vario-bague-27).

[Pressure-setting window: read pressure and adjust the knob](docs/construction/06-peinture.md#l--fenêtre-de-calage-de-laltimètre). Simplified working display in inHg, checked from the front and at an angle. [Package calage-fenetre-28](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/calage-fenetre-28).

[Raised radio: parts, texture and native comparisons](docs/construction/06-peinture.md#m--façade-de-radio-en-relief). This first batch was visual only; COM1 adjustment was added in radio-com-30 below. [Package radio-relief-29](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/radio-relief-29).

[Adjustable COM1 radio: gestures, limits and tests](docs/construction/06-peinture.md#n--régler-la-fréquence-com1). Small knob: 1 MHz; large knob: 25 kHz. Left-click to increase; middle-click to decrease. Generic control on a 25 kHz grid; audio and network operation are not validated. [Package radio-com-30](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/radio-com-30).

### Compass: housing finish

Rounded housing, perimeter seal and four raised screws; unchanged card and fixed mark. [Illustrated construction of eight parts](docs/construction/02-maillage.md#o--comprendre-la-finition-du-compas-pièce-par-pièce) and [before/after comparison, bench and turns](docs/construction/06-peinture.md#o--finition-du-compas). Dimensions remain estimates; simulator tests do not certify a real instrument.

![Improved compass housing in FlightGear](https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-finition-31/face-090.jpg)

[Package compas-finition-31 and evidence](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/compas-finition-31).

[Watch the compass during both turns — 30-second excerpts](https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-finition-31/compas-en-virage.mp4).

### Compass: smooth letters and graduations

An original 4096 × 256 pixel band replaces the small polygon letters. The housing and animation are unchanged. Forty-eight static readings were checked under two lighting conditions, using pilot views and close-ups. Typeface and brightness remain prototype choices.

![Textured compass card in FlightGear](https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-texture-32/10-face-090.jpg)

[Step-by-step tutorial: the label around the drum](docs/construction/06-peinture.md#p--des-lettres-plus-nettes-pour-le-compas) · [Package compas-texture-32](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/compas-texture-32).

Historical reference: **0.1.0-alpha.1**. The version in preparation is in [VERSION](VERSION). See the [SemVer policy](VERSIONING.en.md).

## Junctions and backrest — 0.1.0-alpha.3

The central glazing follows the wing edges. The inner faces are grey.
The shaped backrest has a black half-moon opening and a green strap.
A grille represents the reported opening on the left; its function remains unconfirmed.

[Illustrated tutorial](docs/construction/27-raccords-arriere.md) · [Report](docs/validation/raccords-lot45.md) · [Package](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.3).

## Silhouette correction in preparation

[Batch46](docs/construction/28-silhouette-verriere.md) revises the canopy and rear seat using the maintainer's annotations. The silhouette remains under review; alpha.4 is unpublished.

[Batch DIM-52](docs/construction/31-contacts-sol.md) aligns physical contacts with the wheels and skid.
Ground attitude, taxiing and ground opening were checked in FlightGear.
Manufacturer height remains unresolved. The remaining tyre penetration was corrected in [DIM-53a](docs/construction/32-pneu-au-sol.md).
[Read the results and their limits](docs/validation/contacts-lot52.md).

[Batch DIM-53c](docs/construction/33-pneu-pentes.md) adapts the main wheel to inclined terrain.
Seven native ramps cover slopes of ±25 degrees and combined slopes of ±20 degrees on each axis.
These stationary geometry checks complement the physical rolling test at CYJN.
