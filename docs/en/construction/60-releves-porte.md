# 60 — Survey the rear door before splitting it

[Français](../../construction/60-releves-porte.md)

**Audience:** contributors preparing the moving door. **Goal:** distinguish outline, hinges and variants.
The advance plan is `1fdf202`. This survey uses **0.1.0-alpha.20** without changing its geometry.

## Compare the drawing and model

A hinge connects two parts and permits rotation.
Plate E4 shows two hinges, near the sill and the lower door tip.
The window and lower panel belong to the same door assembly.
The drawing shows a triangular lower panel. The model currently has a decorative U-shaped outline.
This outline does not yet cut an opening in the shell.

![E4 overlay: blue glazing extends above the drawing. The blue lower outline forms a U instead of the black triangle.](../../images/lot84/e4-door-en.png)

Alignment uses the two sill corners. A single scale and rotation are applied.
The [survey report](../../images/lot84/door-survey.json) records landmarks and file hashes.
E4 is a parts illustration: its projection does not guarantee exact orthographic proportions.
The overlay shows where to look. It does not justify automatically reducing glazing height or moving the wings.

The annotated photographs `porte-arriere-bord-annote.png` and `porte-arriere-oblique-annote.png` confirm the tapered lower outline.
They also show the blue stripe and visible fasteners. Originals remain local, as recorded in the [reference register](../../references/corrections-lot46.md).

## Separate manual variants

The local manual is `SGS_233_Parts_and_Maintenance_Manua_A16CC38DA4B67.pdf`.
PDF page numbers count from the first file page.

| Printed pages | PDF pages | Recorded information |
|---|---|---|
| E1–E3 | 135–137 | Fabric-covered door 33317H-1 and frame 33317H-5, aircraft 1 through 379 |
| E4, E6–E7 | 138, 140–141 | Metal-covered door 33317H-7 and frame 33317H-9, aircraft 380 and later |
| E5, E7 | 139, 141 | Revised latch from aircraft 570 |

E4 and E7 identify upper hinge 22A312-3 and lower hinge 22A312-1.
These references identify parts. They do not give positions in metres.
The photographed aircraft serial numbers still need confirmation before all latch details can be selected.

E2 gives some dimensions for the fabric-covered variant:

| Part | Manual indication | Conversion |
|---|---|---|
| Several square frame tubes | 1/2 × 1/2 × .035 inch | 12.7 × 12.7 mm; 0.889 mm wall |
| Polycarbonate window | 1/16 inch | 1.5875 mm thickness |
| Handle rod | 1/8 inch diameter | 3.175 mm diameter |

These thicknesses give neither total width, total height nor door opening angle.
Do not apply them to another variant without checking its parts list.

## Distinguish the door and opposite window

M-ASA version 2.0, dated December 2014, places rear access on the right and an opening window on the left.
Its “Canopies” section is listed in the [source register](../../references/ouverture-verriere.md).
The indexed text was reviewed on 17 December 2026. Direct download returns error 403; no new complete copy was verified.
It describes another aircraft: it confirms the layout without supplying dimensions for our variant.

The model currently has a lower outline on each side. The right door and left window must remain distinct.
The requested reversed opening still needs comparison with actual movement.
The illustrated hinges lie below the forward sloping window edge, not on the rear glazing edge.
This plate alone does not establish full travel or rotation direction in top view.

## Reproduce the comparison

Requirements: Python, project dependencies and Poppler. Put the local manual in `docs/references/originaux/`.
From the repository root:

1. Create the working folder.

```powershell
New-Item -ItemType Directory -Force build/door-survey | Out-Null
```

2. Extract plate E4.

```powershell
pdftoppm -f 138 -l 138 -scale-to 2000 -png docs/references/originaux/SGS_233_Parts_and_Maintenance_Manua_A16CC38DA4B67.pdf build/door-survey/door
```

3. Generate both images and the report.

```powershell
python -m tools.rear_door_survey --scan build/door-survey/door-138.png --output build/door-survey/result
```

Expected output includes `e4-door-fr.png`, `e4-door-en.png` and `door-survey.json`.
Alpha.20 geometry remains unchanged; its latest FlightGear checks are described in [workshop 59](59-bord-avant-verriere.md).
This survey adds no native test. Splitting, animation and their checks remain to be completed.
