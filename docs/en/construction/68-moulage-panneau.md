# 68 — Round the moulding behind the head

Follow-up: corrected outline and validation limits in [workshop 71](71-contour-panneau.md).

**Current state — alpha.27:** corrections and 171 tests verified. See the [final check](#final-alpha27-check--moulding-transition). Earlier trials below explain the changes; their defects do not all describe the current version.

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

## VIS-79C.4 — Manual review and new comparison

B22/B23 (PDF pages 45–46) distinguishes protector 33326-7, padding 33326-11 and grommet 33326-15.
The 14-inch entry concerns the grommet. It specifies neither moulding depth nor opening diameter.
The manual drawing is a parts view, without a usable scale for this relief.

DET-06 shows a rounded upper relief, a shoulder transition and four visible fasteners.
The black half-moon lies below the relief. The oblique photograph provides no depth measurement.

![Empty panel in FlightGear: diffuse relief and a large rectangular foreground volume.](../../images/lot97/cabin-yaw-180-crew-0.jpg)

![Panel with occupants: the head hides part of the relief.](../../images/lot97/cabin-yaw-180-crew-1.jpg)

The model relief is less sharply defined than DET-06. Different lighting prevents a dimensional conclusion.
The empty view also shows a rectangular volume in front of the panel. Identify its source before correction.
These differences prevent closing VIS-79C. No manual dimension supports an additional displacement.

All three panel tests pass. The FlightGear session is closed. Alpha.26 remains unchanged.
[Capture report](../../images/lot97/report.json). The comparison identifies visual differences without certifying real dimensions.

### Possible origin of the rectangles

The `sieges` group contains two flat quadrilaterals using green-grey material 8.
The recipe is in chapter 02, section F. Each face is 540 mm wide.
Its projected height is 350 mm and its longitudinal offset is 130 mm. It has no thickness.
These values describe the mesh, not manufacturer dimensions.
These faces may explain the visible rectangles. A native test with this group hidden is still needed to confirm attribution.

### Attribution confirmed in FlightGear

In a temporary package, only the `sieges` group received a visibility switch. The mesh remains identical.
Both views use the same camera without occupants. The rectangles disappear when this group is hidden.
The moulded panel does not change. The cause is confirmed: the old flat seat faces.

![Old faces visible in front of the panel.](../../images/lot98/seats-visible.jpg)
![Same view with only the old faces hidden.](../../images/lot98/seats-hidden.jpg)

[Isolated test report](../../images/lot98/report.json). The session is closed. The released package remains unchanged.
The next correction must build blue cushions, not merely remove the seats.

### Alpha.27 candidate — Solid cushions

The recipe replaces flat faces with two closed volumes, using estimated 25 mm corners and 40 mm thickness.
Placement references are retained. None of these radii is a manual dimension.

![First blue candidate, before separating the strap material.](../../images/lot99/cabin-yaw-180-crew-0.jpg)

This first test revealed a shared strap material. The recipe now uses a cushion-only material.
The session is closed. Final separate-material rendering and contacts still need verification before release.

### Candidate validation: contacts need correction

The new test confirms blue cushions and an olive strap. The FlightGear session is closed.
The triangle check finds 226 crossing pairs for each detailed occupant. This count does not mean 226 separate defects.
The check covers one static pose, excluding coplanar contacts and full containment. It still rejects the current candidate.

![Blue cushions and olive strap after material separation.](../../images/lot100/cabin-yaw-180-crew-0.jpg)

[Crossing report](../../images/lot100/contacts.json). Compare inherited placement and added thickness before moving parts.
Alpha.27 remains an unpublished candidate.

### Corrected placement behind the back

The old seat reference crossed the body. Cushions now sit behind its rear bound.
An exported-mesh test confirms 5 mm separation for both occupants at both detail levels.
The rear cushion stays ahead of the panel bound. Thickness is reduced to an estimated 20 mm to fit this space.
This clearance does not measure real comfort. Manufacturer dimensions remain unknown.

![Empty view after placement correction, with the olive strap visible.](../../images/lot101/cabin-yaw-180-crew-0.jpg)
![Occupied view after placement correction.](../../images/lot101/cabin-yaw-180-crew-1.jpg)

[Clearance report](../../images/lot101/gaps.json). Workbook reconstruction and the new test pass. FlightGear is closed.
Full alpha.27 candidate validation remains before release.


### Final alpha.27 check — Moulding transition

The upper recess now has a bounded elliptical transition. Maximum depth remains an estimate: 65.10 mm in the mesh.
Manual pages B22/B23 identify the parts but do not specify this depth. DET-06 is the visual reference.
Maximum movement is 23.26 mm from the previous candidate. The outline and the other 121 groups are unchanged.
The half-moon, fasteners and strap passage retain their position.

![Corrected panel in FlightGear without occupants: rounded upper recess above the half-moon.](../../images/lot103/cabin-yaw-180-crew-0.jpg)

![50% before-and-after overlay: fixed outline and changed upper relief.](../../images/lot103/overlay-en.jpg)

The overlay uses the same camera. Clouds differ; this is not a photometric measurement.
DET-06 still has stronger contrast. This comparison checks the general shape without certifying exact dimensional reproduction.

![Occupied view after correction: the rear occupant hides part of the moulding.](../../images/lot103/cabin-yaw-180-crew-1.jpg)

The check finds no proper crossings with the rear body or head at either detail level.
It excludes coplanar contacts and complete containment. Cushion clearances remain 5 mm.
Cushions are closed and their faces point outwards. Their 25 mm radius and 20 mm thickness remain estimates.

[Geometry check](../../images/lot103/geometry.json) · [Cameras and captures](../../images/lot103/report.json).
The FlightGear session is closed. The complete workbook rebuild has no differences.
This stage completes the identified corrections. Maintainer visual acceptance and unknown dimensions remain open.
