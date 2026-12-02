# Project architecture

[Français](../architecture.md) · English

**Audience:** contributors who can read XML and Python.
**Goal:** find the file to change and distinguish physical calculations from the drawing.
**Before starting:** obtain the repository and read the [installation guide](../../INSTALL.en.md).

## From file to image

```mermaid
flowchart TD
  A["Sources XML et AC3D / XML and AC3D sources"] --> B["Paquet / Package"]
  R["Recettes et textures / Recipes and textures"] --> B
  B --> C["FlightGear : chargement / loading"]
  C --> D["JSBSim : forces et contacts / forces and contacts"]
  C --> E["Nasal : commandes et affichage / controls and display"]
  D --> F["Propriétés partagées / Shared properties"]
  E --> F
  F --> G["Animations et image / Animations and frame"]
```

*Figure 1 — Project organization. A property is a value shared by calculations, controls and display.*

The installed package contains `Aircraft/SW233`.
The [sw233-set.xml](../../src/SW233/sw233-set.xml) file selects `jsb`, the JSBSim engine, and `sw233.xml`.
It also loads the visual model, checklists and Nasal scripts.
Nasal is the language used here for small controls and display updates.

The [flight model](../../src/SW233/sw233.xml) defines reference dimensions, masses, contacts and controls.
Its six axes carry aerodynamic forces and moments.
The AC3D mesh describes visible surfaces. It does not replace physical contact points.

## Sources and packaging

Files in [src/SW233](../../src/SW233/sw233-set.xml) are editable aircraft sources.
The [packager](../../tools/package.py) copies them, then prepares panel, livery and occupant textures.
The result includes a launcher, two notices, licence, version and fingerprint manifest.
A manifest detects modified files; it does not certify their author.
The generated `build/` folder is ignored by Git.

The [reconstructor](../../tools/check_workbook.py) assembles French workshop blocks in a new folder.
It executes recipes and compares the result with source files.
English versions are not executed a second time.
After a change, synchronize the corresponding recipe when the workbook contains it.

## Coordinates and units

A **coordinate frame** defines the directions of three axes. Also check its origin before copying a position.

| Use | Axes | Unit or limit |
|---|---|---|
| JSBSim structural positions in `sw233.xml` | X aft, Y right, Z up | Inches for positions marked `IN` |
| AC3D file | Aft, up, left | Metres in this project |
| FlightGear model animations | Aft, right, up | Metres for translations |
| Wheel-script calls to `aircraftToCart` | Forward, right, down | Explicit conversion in `gear.nas` |

Units are stated in XML. Positions do not automatically share the same zero.
Manual page A12 uses stations for example aircraft369.
A difference between stations gives a distance; it does not directly give a coordinate from the mesh nose.
See the [A12 reading](../references/manuel-stations-369.md) and [coordinate workshop](../construction/30-reperes-et-train.md).

The manual gives a maximum chord of 60 inches, or 1.524 m, for wing geometry.
The flight model’s aerodynamic `chord` parameter is 4.3 feet.
These values have different roles. Do not substitute one for the other without reviewing the affected calculations.
The aerodynamic value remains a prototype parameter; the [visual correction](../construction/29-dimensions-et-fuselage.md) cites page A2.

## Controls and flight calculation

Control inputs use `fcs/*-cmd-norm`.
Elevator and trim are added, then limited between −1 and 1.
Normalized spoiler output remains between 0 and 1.
Properties under `aero/sw233/*` serve the model’s internal calculations.

Coefficients have no units. Dynamic pressure and area turn them into forces.
Moments also use reference span or chord.
Angular-rate terms use the model’s `b/(2V)` or `c/(2V)` factors.
Coefficients and friction remain parameters to validate, even when XML is correct.

## Display and scripts

The [visual-model XML](../../src/SW233/Models/sw233-model.xml) links parts to simulator properties.
It animates instruments, control surfaces, spoilers and visible tyre displacement, among other parts.
Livery and occupant models are included separately.

| Script | Role |
|---|---|
| [occupants.nas](../../src/SW233/Nasal/occupants.nas) | Set occupant masses |
| [radio.nas](../../src/SW233/Nasal/radio.nas) | Adjust generic COM1 frequency |
| [language.nas](../../src/SW233/Nasal/language.nas) | Choose placard and checklist language |
| [canopy.nas](../../src/SW233/Nasal/canopy.nas) | Control the front canopy and enforce opening conditions |
| [gear.nas](../../src/SW233/Nasal/gear.nas) | Adapt the visible tyre to compression and the terrain plane |

The tyre script uses five ground probes and updates the display every frame.
It does not simulate elastic rubber deformation.
The [slope trials](validation/roulage-pentes-lot55.md) explain measured accuracy and its limits.
The rear door remains fixed. Towing and wheel braking remain to be implemented.

## Check a change

1. Edit the source and its recipe, if one exists.
2. Run source checks and relevant tests.
3. Rebuild the workbook when its recipe changes.
4. Build a fresh package; check its manifest and resources.
5. Check changes affecting behaviour or appearance in FlightGear.
6. Close the created session and document results, useful images and limitations.

A structural check does not prove fidelity to the real aircraft.
Canopy silhouette, irregular terrain and some dimensions still need validation.
This page describes reviewed sources; it adds no new flight trial.
