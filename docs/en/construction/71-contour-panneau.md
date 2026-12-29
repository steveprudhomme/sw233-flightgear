# 71 — Check the grey panel outline

[Français](../../construction/71-contour-panneau.md) · [Contents](README.md)

**Audience:** cockpit reviewers. **Goal:** compare the corrected panel with the references.
The plan was committed before testing and before the correction. This stage prepares **0.1.0-alpha.28**.

## What the references show

B22 and B23 are PDF pages 45 and 46 of the supplied maintenance manual.
B22 shows a narrower upper panel. B23 distinguishes protector 33326-7, padding 33326-11 and grommet 33326-15.
The “14.00 inches” entry applies to the grommet. It does not specify panel width or recess depth.

Photo DET-06 shows the empty panel: a rounded top recess, shaped shoulders, black half-moon and four fasteners.
DET-02 shows an occupant in front of this panel. People hide some surfaces.
The photographs are oblique. Their perspective does not permit direct depth measurement.
Originals remain local; see the [reference inventory](../../references/details-lot-02.json) for their names and hashes.

## Compare before and after

![Before: grey panel with nearly parallel sides in FlightGear.](../../images/lot107/before-cabin-yaw-180-crew-0.jpg)

The alpha.27 view showed a nearly rectangular outline. The correction gradually narrows the upper panel.

![After: narrower upper panel, with retained half-moon and cushion.](../../images/lot107/after-cabin-yaw-180-crew-0.jpg)

Both views use the same camera. Lighting and perspective differ from the real photographs.
Upper model width changes from 660 to 540 mm. Lower width remains 660 mm.
This outline choice is an estimate; the reviewed manual does not specify these dimensions.
Maximum recess depth remains an estimated 65.10 mm. Upper fasteners follow the new surface.

| Item | Finding | Limitation |
|---|---|---|
| Upper outline | Narrowing added, consistent with B22 and DET-06 | Actual width unknown |
| Central recess | Rounded shape retained | Estimated depth, different contrast |
| Half-moon and strap | Geometry retained | Hidden anchor not reproduced |
| Four fasteners | Present; upper pair follows the panel | Exact type not validated |
| Blue cushions | Closed volumes retained | Estimated thickness and radius |

![After correction with occupants: the head hides part of the moulding.](../../images/lot107/after-cabin-yaw-180-crew-1.jpg)

## Checks performed

Two groups change: the panel and its fasteners. The other 120 groups are identical.
The central 320 mm band and strap opening are unchanged.
Maximum movement is 60.76 mm. This value describes the correction, not a manufacturer dimension.
No proper crossings between the panel and rear body or head are detected at either detail level.
This static check excludes coplanar contacts and complete containment.
The five panel and cushion tests pass. The workbook rebuild has no differences.
Both FlightGear sessions are closed.

[Geometry report](../../images/lot107/geometry.json) · [Before camera](../../images/lot107/before-report.json) · [After camera](../../images/lot107/after-report.json)

## Repeat the check

1. Run the panel check from the repository root.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Check that the result says `OK`.
3. Compare the empty view with DET-06 and B22.
4. Then compare the occupied view to identify hidden surfaces.

VIS-79C geometry corrections are complete for the established differences.
Maintainer visual acceptance remains separate under VIS-79C.12. Undimensioned details are not certified.
Worn harnesses remain in VIS-80, unchanged in this stage.
The recipe is in [the forward shapes chapter](../../construction/24-formes-avant.md).

Stage validation: 171 tests passed; sources and 54 FR/EN pairs checked.

## Alpha.30 recheck — VIS-79C.13

The recheck plan was committed as `10ab67c`, before testing.
The airframe file is identical between the published alpha.28 and alpha.30 revisions.
Worn harnesses changed separately. The panel corrections are therefore retained.

![Empty alpha.30 panel: rounded recess, narrowed sides, four fasteners and strap opening.](../../images/lot110/cabin-yaw-180-crew-0.jpg)

Photograph DET-06 shows a rounded recess with transitions towards the shoulders.
The native view retains these features. Lighting produces different contrast; contrast does not measure depth.
B22 confirms the narrowed outline and four fasteners. B23 lists parts, without width or depth dimensions.
The 540 mm top width, 660 mm bottom width and 65.10 mm recess remain estimates.
The exploded manual drawing and oblique photograph do not support a reliable metric overlay of this relief.

![Occupied alpha.30 view: the rear passenger hides part of the moulding; the front body occupies the foreground.](../../images/lot110/cabin-yaw-180-crew-1.jpg)

This camera faces the panel from the front. It hides the front pilot head, following the cockpit view setting.
Use the empty view to assess shape. Use the occupied view to examine visible areas around the passenger.
This recheck establishes no new measurable panel discrepancy. Geometry remains unchanged.
The three panel checks and two cushion checks pass.
The FlightGear session is closed. These are static views, not a flight test.

[Settings for both views](../../images/lot110/report.json) · [Revision comparison](../../images/lot110/verification.json)

Verifiable VIS-79C work is complete. VIS-79C.12 remains open for your visual acceptance and missing measurements.
This documentation update retains version **0.1.0-alpha.30**; no published package is replaced.

The maintainer has since visually accepted the moulding. Only dimensional confirmation remains open in VIS-79C.12.
