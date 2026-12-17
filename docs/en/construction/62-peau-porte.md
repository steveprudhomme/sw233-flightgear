# 62 — Separate the door skin

[Français](../../construction/62-peau-porte.md)

**Audience:** model contributors. **Goal:** prepare a separate panel without changing the closed silhouette.
Prior plan: `bfef35e`. Prepared version: **0.1.0-alpha.22**.

## Understand the cut

The skin is the outer surface of a part. Plate E7 names the metal door skin: `33317H-39`.
E4 shows this skin in the door assembly, for aircraft 380 and later.
These pages give no overall dimensions. The 430 mm depth remains the estimate presented in [workshop 61](61-contour-porte.md).

The new `porte-peau` group contains 17 faces. A face is a small model surface.
These faces are removed from the fixed `fuselage` group. No fixed copy remains behind the panel.
The door stays closed: this stage prepares its separation without adding an opening control.

## Preserve shape and paint

The cut follows the existing triangle on the actual right-side faces.
Each new point remains on the original triangulated surface. Adjacent faces share the joint points.
This prevents a T-junction: a split edge against an adjacent edge that remains whole.

The painted panel and grid panel use the same positions and texture coordinates as the shell.
Plain, painted and grid modes remain mutually exclusive. The plain group disappears when its replacement is shown.

![The blue panel fills the lower triangle in E4. The glazing still extends above the upper part of the drawing.](../../images/lot86/overlay/e4-door-en.png)

This overlay retains the previous landmarks. Compare it with the [alpha.21 image](../../images/lot85/overlay/e4-door-en.png).
E4 remains a parts illustration, with no guaranteed orthographic projection. The glazing extension requires a separate check.
The cut does not justify an automatic glazing height change.

The [geometry report](../../images/lot86/geometry-diff.json) records hashes and calculated areas.
The other 113 groups remain identical. The total area difference is approximately **0.00000030 m²** after exported coordinate rounding.
This calculated area belongs to the model. It is not a manufacturer dimension.

## Check in FlightGear

![Painted right view: the lower triangle stays closed, with no visible hole or paint discontinuity.](../../images/lot86/native/door-90-paint-000.jpg)

![Right grid view: lines cross the panel and shell without a visible offset.](../../images/lot86/native/door-90-grid-000.jpg)

The session uses the complete package in FlightGear 2024.1.7. Twelve images cover two sides, three modes and two canopy positions.
Occupants are visible. The flight dynamics engine is disabled for this static comparison; no flight test is claimed.
The wing shadow darkens the side. Images preserve this lighting.
The [capture report](../../images/lot86/native/report.json) records the images. The FlightGear process is closed after the session.

## Repeat the checks

Requirements: Python and project dependencies. From the repository root:

1. Check panel projection and separation.

```powershell
python -m unittest discover -s tests -p test_rear_door.py -v
```

2. Check shell continuity.

```powershell
python -m unittest discover -s tests -p test_enclosure.py -v
```

3. Check painted surfaces and their coordinates.

```powershell
python -m unittest discover -s tests -p test_livery_surfaces.py -v
```

4. Rebuild the workbook in a new folder.

```powershell
python -m tools.check_workbook build/door-skin-workbook
```

The first three commands must pass 4, 7 and 12 tests respectively. Reconstruction must match the sources.
If a joint check fails, inspect shared points before changing textures.

## Next work

Glazing and frames are not yet grouped into a moving door.
Axis, travel, latch, inner liner and clearance still require checks before ground opening.
The shell recipe is in [workshop 24](../../construction/24-formes-avant.md); the paint recipe is in [workshop 20](../../construction/20-livree.md).
