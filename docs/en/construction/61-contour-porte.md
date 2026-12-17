# 61 — Correct the lower door outline

[Français](../../construction/61-contour-porte.md)

**Goal:** replace the U-shaped outline with the triangle visible in the manual and photographs.
This page is for contributors. Advance plan: `b6a53f7`. Candidate: **0.1.0-alpha.21**.

## Start from the references

[Workshop 60](60-releves-porte.md) distinguishes the right door from the left window.
Plates E1 and E4 show a triangular lower part connected to the sill and forward edge.
The maintainer’s annotated photographs confirm this shape. Covering and latch variants remain distinct.

![Before: the blue lower outline descends on both sides and forms a U below the black manual triangle.](../../images/lot85/before/e4-door-en.png)

![After: the blue outline follows the E4 triangle. The glazing above remains unchanged.](../../images/lot85/overlay/e4-door-en.png)

Both images retain the same alignment landmarks. The [before](../../images/lot85/before/door-survey.json) and [after](../../images/lot85/overlay/door-survey.json) records preserve hashes.
E4 is a parts illustration without overall door dimensions. Its projection does not permit exact dimensional measurement.

## Place the line on the shell

The tip sits 430 mm below the forward sill. This depth is a graphic estimate, not a manufacturer dimension.
Its model position is approximately x = 1.840 m and z = −0.204 m.
The rear corner meets the sill near x = 2.490 m and z = 0.205 m.
The x axis increases aft; the z axis increases upwards.

The outline follows the transformed shell facets. A facet is a small model surface.
Projection calculates the lateral position on each surface triangle.
This avoids reusing old widths, which placed part of the outline under the paint.

The seal retains an estimated radius of 2.5 mm. Its centre projects 3 mm from the side surface.
Segments are at most 20 mm long in the side plane. This division follows curvature without changing the shell.
Functions `right_shell_y` and `build_enclosure` hold this recipe in `tools/airframe_geometry.py`.
The complete code also appears in [workshop 24](../../construction/24-formes-avant.md).

The false lower left outline is removed. The left window remains present.
The [group comparison](../../images/lot85/geometry-diff.json) confirms that the other 113 groups are unchanged.
They include the shell, glazing, wings and moving canopy parts.

## Check in FlightGear

Two sessions use complete alpha.20 and alpha.21 packages in FlightGear 2024.1.7.
Each session produces eight views: both sides, with or without occupants, canopy closed or open.
Cameras and lighting are identical. The flight model is disabled for this static comparison.

![FlightGear close-ups: old outline mostly hidden in the blue area; new triangle visible on the yellow side.](../../images/lot85/native-comparison-en.png)

Right-side views show the triangle connected to the sill. Left-side views no longer show a false lower panel.
The shape matches the triangular detail in the maintainer’s photographs; no photographic calibration in metres is claimed.
The strut still hides part of the rear edge in this side view.
[Candidate captures](../../images/lot85/native/report.json) and [previous captures](../../images/lot85/native-before/report.json) are archived.
Both FlightGear processes were closed after capture.

## Repeat the checks

Requirements: Python and development dependencies. From the repository root:

1. Check projection and door layout.

```powershell
python -m unittest discover -s tests -p test_rear_door.py -v
```

2. Rebuild the workbook in a new folder.

```powershell
python -m tools.check_workbook build/door-outline-workbook
```

Since alpha.22, the first check must pass four tests. The second must report a rebuild identical to the delivered sources.

## Remaining work

This correction changes the closed outline. The shell is not yet split and the door remains fixed.
The panel, glazing and frame must be separated, and travel established, before adding a ground command.
Hinges, latch and moving clearances require their own checks.
Overall visual fidelity still requires maintainer review.
