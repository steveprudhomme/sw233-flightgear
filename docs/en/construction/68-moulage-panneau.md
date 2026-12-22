# 68 — Round the moulding behind the head

[Français](../../construction/68-moulage-panneau.md) · [Contents](README.md)

**Audience:** people who inspect the cockpit. **Goal:** compare the head recess before and after correction.
**Preparation:** read [the lighting inspection](67-eclairage-panneau.md) and examine empty-cabin photograph DET-06.

## Read the references

DET-06 shows a rounded shape above the strap opening. The alpha.25 model had a flattened crown.
The [photo survey](../../images/lot92/reference.json) retains four approximate landmarks and a 25-pixel reading uncertainty.
These landmarks follow a shading boundary, not a measured edge. Perspective prevents direct depth measurement.

Maintenance manual B22/B23, PDF pages 45–46, separates panel 33326-7, its padding and the opening grommet.
No head-recess dimension was found there. Depth therefore remains a modelling estimate.

## Understand the correction

The centre curve is now rounded. A gradual transition connects it to the shoulders and retained regions.
The centre and nominal 65 mm amplitude remain identical. Mesh sampling nevertheless produces a slightly different maximum depth.
The previous version's material and lighting are retained.

| Check | Result |
|---|---|
| Maximum vertex displacement | 18.37 mm |
| Total exported depth | 65.54 mm before; 65.11 mm after |
| Panel width and height | Unchanged: 660 mm and 1009.53 mm |
| Other groups | 121 unchanged groups |
| Edges, fasteners and half-moon | Unchanged |
| Minimum longitudinal separation | Body: 25 mm; head: 72 mm |

Separation uses exported volume bounds. It proves a gap from this panel without validating comfort or all cockpit contacts.
The [geometry report](../../images/lot92/geometry.json) retains values and both mesh fingerprints.

![Centre section: the corrected blue curve leaves the deepest point progressively; the former red curve has a more pronounced plateau.](../../images/lot92/section-en.png)

The section shows depth against height. The two axes use different scales to make the change readable.
It is not a manufacturer drawing.

## Compare in FlightGear

![Same close-up before and after: the flattened recess becomes rounder and joins the shoulders gradually.](../../images/lot92/comparison-en.jpg)

![Half-opacity overlay of before and after captures: edges remain aligned while recess shading changes.](../../images/lot92/overlay-en.jpg)

Six new captures cover headings 0, 180 and 270 degrees, with and without occupants.
Camera, time and lighting settings repeat stage91. Clouds can vary between sessions.
The flight model is disabled for these poses. The [native session](../../images/lot92/report.json) was closed after capture.

![Corrected panel with occupants visible in FlightGear.](../../images/lot92/cabin-yaw-180-crew-1.jpg)

Shoulders, half-moon and upper junction were inspected. Their positions are retained.
The curvature is improved; final resemblance and real dimensions still require acceptance.
Cushions, harnesses and posture belong to separate ROADMAP tasks.

## Repeat the check

1. From the repository root, run the panel tests.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Check for `OK`.
3. Rebuild the workbook in a new folder.

```powershell
python -m tools.check_workbook build/workbook-moulding
```

The mesh test checks curvature, symmetry, face orientation and absence of zero-area triangles.
The complete recipe is in [forward shapes](../../construction/24-formes-avant.md).
This stage uses version **0.1.0-alpha.26**. Reconstruction and all 169 tests pass.
