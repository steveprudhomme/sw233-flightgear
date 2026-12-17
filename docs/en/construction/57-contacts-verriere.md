# 57 — Locate frame contact with the wing

[Français](../../construction/57-contacts-verriere.md)

**Goal:** locate contacts before moving a part.
This page is for contributors. The prior plan is commit `854c1b8`.
The model remains at alpha.18 during this diagnosis.

## Read the result

The moving frame, seal and screws enter the wings near closure.
At 0%, the check finds 28 interior vertices and 30 moving faces crossing a wing face.
Vertices remain detected through 10%. Face crossings persist through 12% in the examined positions.
A vertex-only check would thus miss some contacts.

![Alpha.18 contacts: interior vertices disappear after 10%, but faces still cross the wing at 12%.](../../images/lot82/contacts-en.png)

Each face is counted once per wing. These counts measure neither penetration depth nor area.
The [full report](../../images/lot82/alpha18-contacts.json) retains names, positions, triangles and file hashes.

## Repeat the check

Requirements: Python, NumPy and Pillow, from the repository root.

1. Run this command.

```powershell
python -m tools.canopy_contact build/canopy-contacts.json --faces
```

2. Open `build/canopy-contacts.json`.
3. Read `hits` for vertices and `proper_face_crossings` for faces.

The calculation uses the pivot, axis, angle and parts from the exported animation file.
It examines 137 positions: every 0.25% through 12%, then every 1% through 100%.
Numerical tolerance is 0.02 mm. This is not a manufacturer-specified clearance.

## Understand the limits

Nine tests use known cubes and triangles, independent of the glider recipe.
Rays classify vertices; edge intersections detect proper face crossings.
This check does not certify coplanar faces or motion between two positions.
A position with no detection thus does not prove complete freedom from collision.

The [E15 and A12 overlays](56-releves-verriere.md) remain necessary to preserve the shape.
E15 gives no external canopy dimension. Any chosen displacement remains a model estimate.
The correction and new FlightGear views remain pending. This diagnosis claims no new FlightGear test.
