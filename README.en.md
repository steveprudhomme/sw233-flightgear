# SW233 — The Schweizer SGS 2-33 for FlightGear

[Français](README.md) · **Free of charge, free software and open source — [GPL-3.0-only](LICENSE.md)**

SW233 reproduces the two-seat **Royal Canadian Air Cadets Schweizer SGS 2-33 glider** in FlightGear.
The project lets you try the model and learn to build it with an illustrated tutorial.

**Experimental prototype.** It supplies the glider and its tools; it does not include FlightGear or scenery.
It does not replace real flight instruction.

**[Try the model](INSTALL.en.md) · [Follow the tutorial](docs/en/construction/README.md) · [View planned work](ROADMAP.md)**

![Yellow and blue glider in FlightGear, viewed from the front quarter, with two occupants and the canopy closed.](docs/images/lot63/crew-confirmed-0.jpg)

*Figure 1 — Candidate 0.1.0-alpha.8, FlightGear capture from VIS-63. The silhouette still requires visual acceptance.*

## Available and planned features

| Status | Features and limitations |
|---|---|
| **Available** | Exterior model, cockpit, instruments, two visible occupants and provisional yellow and blue C-FYLP decoration. |
| **Available** | Front canopy opening on the ground, FR/EN checklists and occupant load settings. |
| **Available** | Main wheel, skid and wing-tip wheels; documented ground checks for specific conditions. |
| **Available** | Moving rudder, elevator, four dive brakes and four aileron assemblies; documented travel. |
| **In progress** | Shape, dimension and flight fidelity against the manual and photographs. |
| **In progress** | A1 top and front comparisons, native underside views; further bilingual documentation and manual conversion. |

The right rear door and front canopy open on the ground. Door and canopy travel, and several small-part dimensions remain estimates.
The **livery** is the glider’s decoration. SW233 is the project name, not the manufacturer’s designation.
The [roadmap](ROADMAP.md) separates completed tasks from open tasks.

## Maturity and project pace

Checked prerelease **0.1.0-alpha.31** corrects [worn harnesses](docs/en/construction/72-harnais-portes.md), following the [grey panel outline](docs/en/construction/71-contour-panneau.md).
The documented automated and visual checks passed; visual acceptance and flight validation remain open.
[VERSION](VERSION) gives the working version, which can differ from the [published packages](https://github.com/steveprudhomme/sw233-flightgear/releases).

The project advances through correction batches, checks and reports. No fixed release schedule is announced.
Read the [change history](CHANGELOG.md) for versions and limitations.
The silhouette, irregular terrain, visible springs and flight-model fidelity still need verification.
A successful check only validates the conditions described in its report.

## Prepare a first trial

| Requirement | What is known |
|---|---|
| Simulator | FlightGear and its data; version 2024.1.7 checked on Windows. Native Linux testing remains pending. |
| Scenery | CYJN, Saint-Jean-sur-Richelieu, for the documented ground start. |
| Package build | Git, Python 3.11 or later and Pillow 12.0.0. |
| Hardware | A computer able to run FlightGear. No SW233 minimum memory, processor, graphics or disk requirement has been measured. |

For a package ready to install, open [GitHub releases](https://github.com/steveprudhomme/sw233-flightgear/releases).
Choose the intended prerelease and its SW233 archive under **Assets**. Read its limitations before downloading.
The **Source code** archives contain sources; they do not replace the built package.
The working candidate shown above is not necessarily available to download.

If you already have the sources, open the [installation guide](INSTALL.en.md).
Otherwise, open PowerShell in a working folder, then follow these four actions.

1. Copy the sources:

```powershell
git clone https://github.com/steveprudhomme/sw233-flightgear.git
```

2. Enter the folder:

```powershell
cd sw233-flightgear
```

3. Install the image tool:

```powershell
python -m pip install Pillow==12.0.0
```

4. If the output folder does not exist, build the package:

```powershell
python tools/package.py --output "build/premier-essai"
```

**Expected result:** `build/premier-essai` contains `Aircraft`, the launcher and a manifest describing the files.
If this folder exists, choose another name. The program refuses to overwrite it.

These commands prepare the package. To open it in FlightGear, [check paths](INSTALL.en.md#check-paths-without-starting), then [start](INSTALL.en.md#start).
The detailed guide gives launcher options and symptom-based troubleshooting.

## Use the model’s controls

| Action | Access | Limitation |
|---|---|---|
| Open the front canopy | **SW233 → Verrière / Canopy**, or the red handle | On the ground; rear door fixed. |
| Read checklists | **SW233 → Checklists / Listes** | Choose **FR / EN** to change language. |
| Set loads | **SW233 → Occupants et centrage** | On the ground; use a decimal point. |
| Hide characters or the livery | **SW233** menu | Hiding a character does not change their mass. |

The [canopy](docs/construction/26-ouverture-verriere.md), [checklists](docs/construction/05-listes.md) and [occupant](docs/construction/11-occupants.md) guides describe the actions in French.
The load-entry number pad remains tracked under AUD-01d.
A full reset closed FlightGear on the test machine. Restart the simulator until the cause is diagnosed.

## Choose a guide and review evidence

| Your goal | Access |
|---|---|
| Choose between learning, acting, looking up and understanding | [Online manual](docs/en/README.md) |
| Learn from age 10 | [Beginner workshop (French)](docs/atelier.md) and [illustrated tutorial](docs/en/construction/README.md) |
| Read offline | [FR/EN manual: PDF, HTML, man and Info](docs/dita/publishing/README.en.md), seven topics; complete workshops still separate |
| Check dimensions | [Manual dimensions (French)](docs/construction/29-dimensions-et-fuselage.md) and [recent A12 comparison](docs/en/construction/40-retouches-profil.md) |
| Review ground contacts | [Tyre on seven ramps (French)](docs/construction/33-pneu-pentes.md) and [wing-tip wheels](docs/en/construction/35-roues-aile.md) |
| Review instruments | [Illustrated instrument-panel tests (French)](docs/construction/06-peinture.md) |
| Find methods and translations | [Validation (French)](docs/validation.md) and [FR/EN tracker](docs/i18n/README.md) |

To rebuild the manual, follow the [DITA publication guide](docs/dita/publishing/README.en.md).
The `python -m tools.manual_pdf` command produces all four formats; the guide provides its options and prerequisites.
No LaTeX engine is required. Full workshop conversion remains separate work.

Written manual dimensions take precedence over measurements taken from images.
A stationary capture does not prove behaviour in flight or while rolling.
Earlier test counts and images remain tied to their version.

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

## Contribute, report a problem and follow changes

- To report a problem or suggest a feature, open a [GitHub issue](https://github.com/steveprudhomme/sw233-flightgear/issues).
- To send a correction, read [CONTRIBUTING](CONTRIBUTING.en.md), then open a [pull request](https://github.com/steveprudhomme/sw233-flightgear/pulls).
- To join discussions, follow the [code of conduct](CODE_OF_CONDUCT.en.md).
- To follow the project, read [CHANGELOG](CHANGELOG.md), [releases](https://github.com/steveprudhomme/sw233-flightgear/releases) and [maintainer information](MAINTAINERS.en.md).

Technical discussions take place in issues and pull requests. No other community channel is listed here.
In a report, include the version, steps followed and observed result.

Documentation follows the [accessible writing guide](docs/en/guide-redaction.md).
Translation and the [bilingual code review (French)](docs/developpement/revision-code.md) proceed in stages.
Editorial review does not replace an accessibility audit or testing with beginner readers.

| Folder | Contents |
|---|---|
| `src/SW233/` | Aircraft files |
| `docs/` | Tutorials, references and validation results |
| `tools/` | Construction recipes and checking tools |
| `tests/` | Automated tests |
| `build/` | Generated results, excluded from Git tracking |

The project uses [SemVer](VERSIONING.en.md) and [GPL-3.0-only](LICENSE.md).
Historical FlightGear and JSBSim resources are neither redistributed nor relicensed here.
Versions distributed under MIT retain their [historical notice](LICENSES/MIT-historical.txt).
AI-assisted files also require human review, particularly for aeronautical matters.

[Separate door panel](docs/en/construction/62-peau-porte.md).
