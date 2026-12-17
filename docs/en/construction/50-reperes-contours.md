# 50 — Measure before moving a part

[Français](../../construction/50-reperes-contours.md)

**Goal:** compare alpha.14 model outlines with manual drawing A1.
A landmark is a point selected on the drawing and the model.
The overlay uses both complete wing tips in the top view.
It keeps one scale for both axes.

![A1 overlay: red model points, green manual points, with the horizontal tail too far forward.](../../images/lot77/audit/audit-en.png)

This image comes from the mesh. It is not a FlightGear screenshot.
Parts retain their original positions during measurement.

## Read the differences

A positive value calls for an aft movement in this alignment.
Points are selected manually, with an estimated uncertainty of four pixels per point.
At this scale, four pixels represent about four centimetres.
A difference between two readings retains a conservative eight-centimetre margin.
This margin does not cover possible scan distortion.

| Landmark | Estimated longitudinal difference |
|---|---:|
| Hull nose tip | −0.026 m |
| Tail leading edge | +0.178 m |
| Tail trailing edge | +0.205 m |
| Left wing transition | +0.072 m |
| Right wing transition | +0.074 m |

The nose is close to the reference outline. Its width still needs a separate review.
Moving the fuselage and tail together therefore does not resolve these differences.
The tail needs a longitudinal position check.
Wing differences remain comparable to the reading margin.
Keep the dimensioned J1 station at 135.5 inches before another outline correction.

## Check the references

A2 specifies an overall length of 25 feet 9 inches, or 7.8486 metres.
A2 also specifies a tail span of 93 inches.
However, the exported hull starts at x = 0.174 m.
The tail trailing edge remains at x = 7.8486 m.
Their distance is therefore 7.6746 m, not 7.8486 m.
The model origin and the current hull tip are different landmarks.

The earlier nose correction adds a variable displacement, greatest at the tip.
Check the length reference and the relevant endpoints before moving the tail.
A12 locates the root leading edge at station 66.34 inches.
Its stations support longitudinal checks; its heights remain graphic readings.

## Reproduce the comparison

From the repository root, run:

```powershell
python -m tools.outline_audit --output docs/images/lot77/audit
```

Open `audit-en.png` to see the overlaid points.
Read `measurements.json` for coordinates and source hashes.
Complete manual, mesh and overlay images remain available in that directory.

This stage is a diagnosis. It does not change geometry or replace FlightGear checks.
The next correction must check the hinge, texture, top view and side view.
