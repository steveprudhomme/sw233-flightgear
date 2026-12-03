# 43 · Round the horizontal tail

[Français](../../construction/43-empennage-arrondi.md) · English

**Audience:** someone comparing the glider’s shapes.
**Goal:** distinguish published dimensions from the shape selected for the model.
**Before starting:** read the [top-view comparison](42-vues-a1.md) and identify the glider’s tail.

**Batch status:** alpha.10 candidate checked. Shapes and placement still require visual acceptance.

## Identify the two parts

The horizontal tail has a fixed part, the **stabilizer**, and a moving part, the **elevator**.
The hinge is the line around which the moving part turns.
The trailing edge is the last edge reached when following the part towards the tail.

The previous comparison showed clipped corners at the tips. The new outline replaces those corners with circular arcs.
Its overall shape resembles a capsule: a straight central part with rounded ends.
This rounding is a model construction choice. The manufacturer’s exact outline has not been established.

## Find the manual dimensions

Drawing A2, PDF page 9 of the maintenance manual, gives the following values.
Span is the distance between the two tips, viewed from above.
The stated surface is an area; it is not the length of an edge.

| Quantity | Published value | Conversion used |
|---|---|---|
| Horizontal tail span | 93 inches | 2.3622 m |
| Stabilizer area | 11.28 square feet | 1.0479462912 m² |
| Elevator area | 9.23 square feet | 0.8574950592 m² |

One inch equals 0.0254 m. One square foot equals 0.09290304 m².
The converted decimal places come from calculation; they do not add precision to the published values.
The outline is calculated to match these projected areas and this span.
Matching an area does not establish that all curves and thicknesses are correct.

## Compare the new outline

1. Find the stabilizer tips in the top view.
2. Follow each rounded end to the trailing edge.
3. Compare the coloured outline with drawing A1.
4. Find the forward offset that remains to be corrected.

![Top view of the alpha.10 candidate in FlightGear, showing the rounded horizontal tail tips.](../../images/lot69/top.jpg)

*Figure 1 — Native view checked in this batch. Perspective prevents direct span measurements.*

![Model and A1 drawing overlay, intended to compare rounded ends and the horizontal tail’s longitudinal offset.](../../images/lot69/a1-top-overlay.png)

*Figure 2 — Top-view comparison. Longitudinal placement remains provisional; the offset identified on A1 is not corrected here.*

To rebuild the comparison from the repository:

```powershell
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/comparaison-empennage
```

Keep the same scale on both axes. Do not stretch the drawing to make outlines coincide.
Scan and alignment limitations remain those described in [workshop 42](42-vues-a1.md).

## Inspect the rotation

1. Find the fixed stabilizer.
2. Compare both elevator positions.
3. Check that the moving part remains joined to its hinge.
4. Check that the stabilizer stays still.

![Elevator at the minus 23-degree inspection position, with a fixed stabilizer.](../../images/lot69/elevator--23.jpg)

*Figure 3 — Imposed effective position: −23°, with a null flight model.*

![Elevator at the plus 23-degree inspection position, with a fixed stabilizer.](../../images/lot69/elevator-23.jpg)

*Figure 4 — Imposed effective position: +23°, with a null flight model. These images alone do not validate control from a joystick.*

## Find the model reference points

These numbers are construction parameters, in metres within the model’s local coordinate system.
They are not certified manufacturer measurements.

| Reference point | Construction value |
|---|---|
| Longitudinal hinge position | `x = 7.450620064589117` |
| Hinge height | `z = 0.11` |
| Retained trailing-edge position | `x = 7.8486` |

The flight model keeps its settings. This correction concerns visible geometry.
It does not validate flight performance or aerodynamic forces.

## Check and record results

From the repository, run the targeted geometry check:

```powershell
python -m unittest discover -s tests -p test_horizontal_tail.py
```

Record the actual result, tested package and observed positions before closing the batch.
After native tests, close the FlightGear session created for this check.
Local results are available: 128 tests passed in 54.679 seconds.
Three new tests check A2 areas, symmetry and the exported hinge. Tutorial reconstruction also passes.
The six native views cover the top, bottom, front and three elevator positions: −23°, 0° and +23°.
The rounded ends and movement are visible. The FlightGear process created for this test is closed.
The API returns ±0.401426 rad for a request of ±0.40142572795869574 rad.
The difference is about 0.000000272 rad. It exceeds the first threshold of 0.00000001 rad.
The repeat passes with a 0.000001-radian threshold, compatible with this numerical rounding.
Positions are imposed with a null flight model. This test does not validate the control chain from a joystick.
The 128 local tests also include the existing JSBSim elevator tests.

**Working version:** 0.1.0-alpha.10. The selected rounding and longitudinal placement still require acceptance.
Beginner reader trial and published-document accessibility audit: not performed.
