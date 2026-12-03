# 41 · Separate the rudder

[Français](../../construction/41-gouvernail.md) · English

**Audience:** people checking the glider’s visual controls.
**Goal:** distinguish the fixed vertical tail from its moving part.
**Prerequisites:** alpha.9 package and FlightGear to reproduce the views.

## Identify the parts

The fin is the fixed vertical part. The rudder is the moving part behind it.
Its upper part extends forward: this is the balance horn.
The maintenance manual shows this separation on G1, PDF page 180.
The supplied tail photograph shows a blue rudder and yellow fin.
The exact hinge position remains estimated. The neutral outer outline remains that of the alpha.8 candidate.

The new mesh has one fixed object and one moving object made of two faces.
The upper part and rear blade rotate together about an inclined axis.
The paint generator copies the main model’s rotation. The diagnostic grid also uses this rotation.

## Compare positions

1. Observe the blue part in the neutral view.
2. Compare its position in the other two views.
3. Check that the yellow part stays fixed.

![Blue rudder at neutral, behind the yellow fin.](../../images/lot65/paint-0.jpg)

*Figure 1 — Native view in FlightGear 2024.1.7; provisional geometry and colour.*

![Rudder deflected left, with upper part and rear blade moving together.](../../images/lot65/paint--35.jpg)

*Figure 2 — Forced effective position of −0.35 rad, approximately −20.05 degrees.*

![Rudder deflected right, with the fixed fin retained.](../../images/lot65/paint-35.jpg)

*Figure 3 — Forced effective position of +0.35 rad, approximately +20.05 degrees.*

## Check the test scope

Capture forces the effective-position property with a null flight model.
It checks rendering at three positions in three modes: original, paint and grid.
It does not check the complete chain from physical rudder pedals.
The [native report](../../images/lot65/rudder-native.json) preserves all nine positions and the package used. The session is closed.

Local checks verify total area, both hinge points and movement to the right.
They also verify the exact rotation copied onto painted surfaces.
To run focused checks from the repository:

```powershell
python -m unittest discover -s tests -p test_rudder_geometry.py
python -m unittest discover -s tests -p test_livery_surfaces.py
```

## Distinguish prototype and manufacturer

Manual A2, PDF page 9, specifies 30 degrees left and right, with a 2-degree tolerance.
The flight model retains its historical 0.35 rad limit, approximately 20.05 degrees.
Visual rotation follows this effective position. This stage does not yet correct the flight-model stop.
Aerodynamic coefficients remain unchanged. The manufacturer limit requires a separate stage with flight tests.
The mesh remains thin: thickness, detailed hinges and cables are not reproduced here.

**Working version:** 0.1.0-alpha.9. Visual acceptance and flight validation remain open.
Beginner reading trial and published accessibility audit: not performed.

All 125 tests passed. After final formatting, the 15 focused tests and style check passed.
