# SW233 · The Schweizer SGS 2-33 for FlightGear

[Français](README.md) · English

SW233 is a free, open-source model of the two-seat **Schweizer SGS 2-33** glider for the FlightGear simulator.
The project aims to reproduce aircraft used by the Royal Canadian Air Cadets faithfully.
SW233 is the project name, not the manufacturer’s designation.

This page helps people who want to try the model, follow its construction or contribute.
You do not need coding knowledge to choose a starting point.

The [manual](docs/en/README.md) offers four paths: learn, complete a task, look up a reference and understand.
Its [symptom-based troubleshooting](docs/en/README.md#solve-a-problem) helps resolve common problems.

## Where should I start?

| Your goal | Guide to open |
|---|---|
| Install and try the glider | [Windows installation](INSTALL.en.md) |
| Learn how to build the model | [Beginner workshop, from age 10 (French)](docs/atelier.md) |
| Find a part or construction step | [Illustrated tutorial contents](docs/en/construction/README.md) |
| Review work in progress | [Roadmap (French, recent tasks bilingual)](ROADMAP.md) |
| Read changes in a version | [Version history (French, recent entries bilingual)](CHANGELOG.md) |
| Find a translation | [French and English guides](docs/i18n/README.md) |

## What is the current status?

**The model remains an experimental prototype.** The working version is listed in [VERSION](VERSION).
It may contain changes absent from the [published packages](https://github.com/steveprudhomme/sw233-flightgear/releases).
Corrections to the profile, nose and skid are in progress in batch **VIS-58**.
They have not yet been fully validated.

The prototype includes a front canopy that opens on the ground, two visible occupants, instruments and bilingual checklists.
Both wing-tip wheels and their ground contacts have been built.
The yellow and blue paint scheme, called a **livery**, provisionally represents C-FYLP.

The canopy and overall silhouette still require visual acceptance.
Some dimensions come from the maintenance manual; others remain estimates based on photographs.
Irregular terrain and visible spring deformation have not been validated.
The flight model still needs verification: this project is not intended for real flight instruction.

### Compare the model with the manual

The comparison below shows differences before VIS-58.
It aligns the manual drawing and the model using the centres of the two wheels.

![Three profile panels: manual drawing, model projection and overlay. The nose, canopy and skid show differences.](docs/images/lot57/a12-profile-en.png)

*Figure 1 — Baseline before correction, batch VIS-57. This model projection is not a FlightGear screenshot.*

[Workshop 36](docs/en/construction/36-comparaison-a12.md) explains the method, pilot reference points and drawing limitations.
Written dimensions in the manual take precedence over measurements taken from the image.

## Prepare a first trial

**Before starting:** install Git, Python 3.11 or later, FlightGear and its data files.
Starting on the ground also requires CYJN scenery, at Saint-Jean-sur-Richelieu.
The [installation guide](INSTALL.en.md) explains which paths to supply and how to handle common errors.
FlightGear 2024.1.7 has been checked on Windows. Native Linux testing remains pending.

1. Open a terminal in the folder where you want to create the project.
2. Copy the project sources:

```powershell
git clone https://github.com/steveprudhomme/sw233-flightgear.git
```

3. Enter the copied folder:

```powershell
cd sw233-flightgear
```

4. Install the image tool:

```powershell
python -m pip install Pillow==12.0.0
```

5. Build a package in a new folder:

```powershell
python tools/package.py --output "build/premier-essai"
```

**Expected result:** `build/premier-essai` contains `Aircraft`, the launcher and a manifest describing the files.
If that folder already exists, choose another name. The program refuses to overwrite it.

6. Follow [Check paths without starting](INSTALL.en.md#check-paths-without-starting).
7. If the paths are valid, follow [Start](INSTALL.en.md#start).

These steps prepare the package. They do not automatically start FlightGear.
The guide lets you check the paths before opening the simulator.

## Use the model’s features

| Action | Where to find it | What to know |
|---|---|---|
| Open the front canopy | **SW233 → Verrière / Canopy**, or the red handle | Ground opening; travel remains estimated. The rear door remains fixed. |
| Read checklists | **SW233 → Checklists / Listes** | Choose **FR / EN** to change language. |
| Set loads | **SW233 → Occupants et centrage** | Adjust on the ground. Use a decimal point. |
| Hide characters or the livery | **SW233** menu | Hiding a character does not replace setting their mass. |

The [canopy](docs/construction/26-ouverture-verriere.md), [checklists](docs/construction/05-listes.md) and [occupants](docs/construction/11-occupants.md) sheets show the actions and limitations in French.
Numeric-keypad input for loads remains tracked as AUD-01d in the roadmap.
A full reset closed FlightGear on the test machine. Restart the simulator while diagnosis remains pending.

## Examine evidence and limitations

| Topic | Reference dossier |
|---|---|
| Fuselage and wing dimensions | [Dimensions from the manual (French)](docs/construction/29-dimensions-et-fuselage.md) |
| Profile, skid and pilot positions | [Comparison with page A12](docs/en/construction/36-comparaison-a12.md) |
| Main wheel on a slope | [Tyre tests on seven ramps (French)](docs/construction/33-pneu-pentes.md) |
| Wheels at the wing tips | [Construction, tests and estimated dimensions](docs/en/construction/35-roues-aile.md) |
| Instruments and cockpit views | [Illustrated instrument-panel tests (French)](docs/construction/06-peinture.md) |
| Overall test approach | [Validation methods (French)](docs/validation.md) |

A successful test validates only the conditions described in its dossier.
A stationary screenshot does not establish behaviour in flight or while rolling.
Older test counts and images belong to their respective batches.
Use the version history to find their context.

### Videos from earlier stages

These videos show older versions. They are historical references, not previews of the current model.
Direct links remain usable when the embedded player does not appear.
Annotations in these archives remain in French.

<details>
<summary>Batch 40 presentation · 28 seconds</summary>

<video id="visuel40" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/spoilers-open.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/presentation-visuelle-40.mp4"></video>

Spoilers, instruments and occupants, with the aircraft stationary.
[Open the MP4 video](https://github.com/steveprudhomme/sw233-flightgear/releases/download/visuals-40/presentation-visuelle-40.mp4).

</details>

<details>
<summary>Variometer · 17 seconds</summary>

<video id="vario" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/rentres.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/variometre-cyjn.mp4"></video>

Glider descent and the effect of spoilers.
[Open the MP4 video](https://github.com/steveprudhomme/sw233-flightgear/releases/download/variometre-07/variometre-cyjn.mp4).

</details>

<details>
<summary>Compass in turns · 30 seconds</summary>

<video id="compas" controls playsinline preload="none" width="960" style="max-width:100%" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/nord.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/compas-en-virage.mp4"></video>

Compass readings during turns at CYJN.
[Open the MP4 video](https://github.com/steveprudhomme/sw233-flightgear/releases/download/compas-virages-05/compas-en-virage.mp4).

</details>

<details>
<summary>Flight at CYJN · 1 minute 23 seconds</summary>

<video id="film" controls playsinline preload="none" style="max-width:100%" width="960" poster="https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.jpg" src="https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.mp4"></video>

Spoilers viewed from the cockpit and above, followed by a sideslip and enlarged yaw string.
[Open the MP4 video](https://github.com/steveprudhomme/sw233-flightgear/releases/download/demo-cyjn-02/SW233-CYJN-v2.mp4).

</details>

## Contribute and find the sources

To report a problem, open an [issue](https://github.com/steveprudhomme/sw233-flightgear/issues).
Include the version, steps followed and observed result.
To propose a correction, read the [contribution guide](CONTRIBUTING.en.md) and [code of conduct (French)](CODE_OF_CONDUCT.md).

Documentation follows the [accessible writing guide](docs/en/guide-redaction.md).
It specifies references to WCAG 2.2, Canadian plain language, Québec curricula and Simple French.
Translation and the [bilingual code review](docs/developpement/revision-code.md) proceed in stages.
Editorial review does not replace an accessibility audit or testing with beginner readers.

| Folder | Contents |
|---|---|
| `src/SW233/` | Aircraft files |
| `docs/` | Tutorials, references and validation results |
| `tools/` | Construction recipes and checking tools |
| `tests/` | Automated tests |
| `build/` | Generated results, excluded from Git tracking |

The project uses [SemVer versioning](VERSIONING.en.md) and the [GPL-3.0-only licence](LICENSE.md).
Historical FlightGear and JSBSim resources are neither redistributed nor relicensed here.
Versions distributed under MIT retain their [historical notice](LICENSES/MIT-historical.txt).
The [project maintainers](MAINTAINERS.md) oversee contributions.
Files produced with AI assistance also require human review, particularly for aeronautical matters.
