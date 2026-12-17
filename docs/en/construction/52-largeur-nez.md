# 52 — Refine the nose and connect the canopy

[Français](../../construction/52-largeur-nez.md)

**Goal:** compare five nose widths, then check the parts that must follow its shape.
Lot78 prepares alpha.16. The advance plan is commit `7e8dee2`.

## Compare the same drawing before and after

![Before: the pink outline extends beyond the black drawing near the windshield.](../../images/lot78/before/nose-en.png)

![After: five green lines mark the compared sections; the pink outline follows the black drawing more closely.](../../images/lot78/after/nose-en.png)

Both images use A1, the same wing landmarks and a uniform scale.
The mesh projection permits measurement without perspective.
FlightGear captures then check appearance and movement.

| Distance x from the model reference | Width read from A1 | Before | After |
|---|---:|---:|---:|
| 0.94 m | 0.72 m | 0.86 m | 0.72 m |
| 0.79 m | 0.70 m | 0.80 m | 0.69 m |
| 0.64 m | 0.68 m | 0.73 m | 0.67 m |
| 0.50 m | 0.60 m | 0.63 m | 0.61 m |
| 0.35 m | 0.48 m | 0.47 m | 0.47 m |

These widths are graphic estimates. The selected reading margin is approximately 0.08 m.
A small difference does not prove centimetre accuracy.
Possible scan distortion is not measured.

C1, C2 and C7 describe the structure and nose assembly.
They do not provide the five external widths required here.
We keep this distinction between written dimensions and graphic readings.
The tip, wheels and side-profile heights stay in place.

![A12 profile after the width correction: drawing, projection and overlay.](../../images/lot78/after-a12/a12-profile-en.png)

## Move the adjacent parts together

The width reduction is gradual between the tip and windshield.
The glass, frames, seal and hinges follow the new edges.
The junction returns to the existing width near the wing.
The rear canopy shape still needs closer comparison.

The instrument panel is now 0.68 m wide.
The vertical-speed instrument moves 40 mm towards the centre.
This instrument indicates the climb or descent rate.
Its glass, fittings, texture and needle axis move together.
Its diameter and calibration remain unchanged. These positions remain model choices.

## Check opening in FlightGear

1. Load the alpha.16 package.
2. Stop the glider on the ground.
3. Open the canopy with its usual control.
4. Observe the junction near the wing during movement.
5. Close the canopy.
6. Check that the frame returns to the hull edge.
7. Close FlightGear after the check.

![Closed canopy in FlightGear after the nose width reduction.](../../images/lot78/native/closed.jpg)

![Canopy halfway open; the frame moves with the glass.](../../images/lot78/native/intermediate.jpg)

![Open canopy; the rear glazing stays in place.](../../images/lot78/native/open.jpg)

![Pilot view: all three instruments remain inside the narrower panel.](../../images/lot78/native/cockpit.jpg)

The automated check uses FlightGear 2024.1.7 and a null flight model.
It sets ground contact and zero speed to operate the actual opening control.
These are test conditions: the captures show a scene at altitude.
Recorded positions are 0, 0.5, 1, then 0. The test process is closed.
This checks animation without validating flight behaviour.

## Rebuild the comparisons

```powershell
python -m tools.nose_audit --output docs/images/lot78/after
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --mesh src/SW233/Models/sw233.ac --output docs/images/lot78/after-a12
```

JSON files retain measurements and source hashes.
Tests check five widths, instrument rim containment and the vertical-speed needle pivot.
The DITA PDF manual remains limited to its published topics; this workshop remains available in Markdown.
