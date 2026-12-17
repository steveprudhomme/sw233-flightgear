# 51 — Reposition the horizontal tail

[Français](../../construction/51-position-empennage.md)

**Goal:** bring the tail closer to the reference drawing without changing its areas or span.
Alpha.15 moves the horizontal tail aft by 0.174 m.
The hinge and texture regions follow this movement.

![After correction: the pink tail outline meets the black edges of drawing A1.](../../images/lot77/after/audit-en.png)

The [previous comparison](50-reperes-contours.md) uses exactly the same landmarks and scale.
The nose and wings retain their positions.

| Tail edge | Previous difference | New difference |
|---|---:|---:|
| Leading | +0.178 m | +0.004 m |
| Trailing | +0.205 m | +0.031 m |

These values are readings from drawing A1, with a conservative margin of about 0.08 m.
The small final values therefore do not prove millimetre accuracy.

## Retain dimensions and explain the choice

A2 specifies a 93-inch span, 11.28 square feet of stabilizer and 9.23 square feet of elevators.
All three values are retained.
G18 and G24 show the rounded outline and the separation of fixed and moving parts.
G20 describes attachments. These pages do not provide a numeric longitudinal tail station here.

The hull starts at x = 0.174 m since the nose correction.
The trailing edge moves to x = 8.0226 m.
The distance between these landmarks is 7.8486 m, the nominal A2 length.
This model convention excludes the nose handle.
**A2 does not specify the endpoints of this dimension. This interpretation remains unconfirmed.**
Length including the handle becomes 8.0226 m. Do not report it as a validated manufacturer dimension.
The decision combines this convention with improved A1 and A12 overlays.
It changes neither wheel stations nor the flight model.

![A12 side comparison: manual, mesh and overlay after moving the tail.](../../images/lot77/after-a12/a12-profile-en.png)

The hinge is at x = 7.624620064589117 m and z = 0.11 m.
Its axis remains transverse. Elevator travel remains ±23°.

## Check in FlightGear

1. Load the alpha.15 package.
2. Enable the livery.
3. Observe the tail from above.
4. Move the elevator control.
5. Check that blue surfaces rotate around their common edge.
6. Close FlightGear after the comparison.

![FlightGear top view: yellow stabilizer and blue elevators after correction.](../../images/lot77/native/top.jpg)

Captures cover top, bottom, front and three forced elevator positions.
FlightGear 2024.1.7 confirms −23°, 0° and +23°, within its numeric rounding.
These visual checks use a null flight model. They do not validate a real manoeuvre or a joystick.
Both test processes are closed after captures.

## Reproduce the overlays

```powershell
python -m tools.outline_audit --output docs/images/lot77/after
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --mesh src/SW233/Models/sw233.ac --output docs/images/lot77/after-a12
```

Targeted checks cover areas, symmetry, hinge, span and the length convention measured from the hull.
The complete workbook rebuild succeeds.
Nose width, wing junctions and other VIS-77 details remain open.

Stage result: 140 tests passed, 34 translation pairs checked and style check passed.
