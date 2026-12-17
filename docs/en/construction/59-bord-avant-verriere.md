# 59 — Slope the small front canopy rim

[Français](../../construction/59-bord-avant-verriere.md)

**Goal:** bring the front junction closer to E15 while retaining the crown seen in the photograph.
This page is for contributors. The prior plan is `fbd5882`; the candidate is **0.1.0-alpha.20**.

## Read two different references

E15 shows a sloping front rim. The photograph `verriere-bombe-annote.png` also shows a small crown near the wing.
The comparison retains the same anchors before and after correction. It uses one scale and a rotation.
Horizontal reflection only orients the model like the photograph, whose nose points right.
Original photographs and their overlays remain stored locally. The [survey](../../images/lot83/landmarks/front-rim.json) gives the anchors used.

| Graphic landmark | Before | After | Reading margin |
|---|---:|---:|---:|
| Front rim crown on E15 | 16.2 pixels | 4.2 pixels | 8 pixels |
| Same point on the photograph | 2.9 pixels | 0.7 pixel | 3 pixels |

These values are distances on images. They do not measure a dimensional error on the real aircraft.
The photograph was already within its reading margin before correction. It confirms compatibility, not a measured dimensional improvement.

![E15 close-up: nearly vertical old red junction, sloping new blue junction, and selected landmark circled in purple.](../../images/lot83/landmarks/front-rim-en.png)

## Keep the nose and frame connected

The top of the small front rim moves forward by 25 mm. This is estimated; E15 does not specify this dimension.
Displacement decreases toward the nose and reaches zero at x = 1.075 m in the glazing.
Coordinates use the model frame, where x increases toward the tail.
Nose, glass and frame sections remain connected. Their common arc retains all 33 vertices.
Function `build_enclosure`, in `tools/airframe_geometry.py`, contains this adjustment and bilingual comments.

The crown stays in the same place: approximately x = 1.864 m and z = 0.815 m.
The photographic overlay places it near the visible contour. Remaining E15 differences do not justify automatically flattening it.
The sill, pivot and wing clearance obtained in alpha.19 are retained.

![E15 side overlay with the candidate: sloping front rim and retained crown near the rear frame.](../../images/lot83/survey/e15-canopy-en.png)

## Check other views

The [A12 overlay](../../images/lot83/profile/a12-profile-en.png) and [A1 top overlay](../../images/lot83/plan/a1-top-en.png) are regenerated.
The A1 front drawing remains truncated on the left. Alignment uses its centre and complete right half-wing.
These general drawings cannot independently confirm such a small displacement.

In FlightGear 2024.1.7, 50 captures cover the same views and positions as workshop 58.
All 14 native assertions pass. Both occupants appear in the intended captures.
Positions are imposed with the flight model disabled; no flight or duration test is claimed.

![FlightGear: closed front junction, connected nose and frame, and two visible occupants.](../../images/lot83/native/close-140-crew-1-000.jpg)

![FlightGear: initial opening at 12%, with both occupants.](../../images/lot83/native/close-140-crew-1-012.jpg)

The session was closed. Reports for [general views](../../images/lot83/native/canopy-report.json) and [close-ups](../../images/lot83/native/close-report.json) retain hashes.

## Repeat the checks

Requirements: Python and development dependencies, from the repository root.

1. Run the junction and contact tests.

```powershell
python -m unittest tests.test_front_rim tests.test_mesh_contact -v
```

2. Rebuild the workbook in a new folder.

```powershell
python -m tools.check_workbook build/front-rim-workbook
```

3. Read the [137-position report](../../images/lot83/contacts.json).

The check detects no interior vertex or proper crossing with the wings at examined positions.
Coplanar surfaces, continuous motion and final silhouette acceptance remain open.
This correction does not complete the rear door or other cockpit details.
