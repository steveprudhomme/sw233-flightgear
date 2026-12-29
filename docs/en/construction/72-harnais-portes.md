# 72 — Make worn harnesses visible

**Current state:** alpha.30 adds the thickness described at the end of this page. The first section presents the alpha.29 correction.

[Français](../../construction/72-harnais-portes.md) · [Contents](README.md)

**Audience:** cockpit reviewers. **Goal:** see straps and adjusters on both occupants.
The VIS-80 plan precedes the correction. VIS-80.1 prepares integration after alpha.28.
This correction forms prerelease **0.1.0-alpha.29**.

## Read the references

The manual identifies installation 22D321 in B2. Drawing K1 and lists K2/K3 are PDF pages 297–299.
K2 names shoulder harness 1B320-1, seat belt B-14 and harness B-15.
These references do not prove that the photographed equipment exactly matches the older drawing.

DET-02 shows olive straps and open metal parts. DET-06 shows straps without an occupant.
A brand on a label does not identify the exact model.
See the [photo inventory](../../references/details-lot-02.json). Originals remain local.

## Understand the defect

![Before: flat pockets hide the front occupant’s straps.](../../images/lot108/before-harness-front.jpg)

Large strap faces crossed the torso. Flat pockets also hid their middle sections.
The old solid adjusters partly entered the clothing.
The check found 278 crossing triangle pairs across both occupants and detail levels.
This number does not represent 278 independent defects.

![After: continuous straps and metal frames remain visible in front of clothing.](../../images/lot108/after-harness-front.jpg)

Straps now follow the chest curve. Pockets also follow this curve, below the straps.
Adjusters become open frames. Their placement follows the strap path.
The olive colour is lighter to distinguish straps from clothing.

![Corrected rear harness with visible open adjusters.](../../images/lot108/after-harness-rear.jpg)

The front camera was moved closer to keep the instrument panel clear of the adjusters.
Before/after comparisons use the same camera positions. Clouds can differ.
Both FlightGear sessions are closed.

## Read the measurements

| Model measurement | Value | Status |
|---|---|---|
| Nominal strap width | 30 mm | Retained estimate |
| Metal frame, between centre lines | 40 × 40 mm | Estimate |
| Frame bar radius | 3 mm | Estimate |
| Minimum sampled clearance, detailed model | 1.33 mm | Clothing check |
| Minimum sampled clearance, simplified model | 7.04 mm | Clothing check |

The reviewed manual does not specify the first three dimensions. They are not manufacturer dimensions.
The final check finds no proper crossings with the torso or pelvis, and no triangle centroids inside them.
A second check compares strap vertices and face centroids against clothing, pockets and name labels.
It does not prove the absence of every contact between samples. Coplanar contacts are not covered.

[Geometry report](../../images/lot108/geometry.json) · [Before cameras](../../images/lot108/before-report.json) · [After cameras](../../images/lot108/after-report.json)

## Repeat the check

1. From the repository root, run the strap test.

```powershell
python -m unittest discover -s tests -p test_harness_clearance.py -v
```

2. Check for the result `OK`.
3. Compare front and rear captures with the straps visible in DET-02.

The complete recipe remains in [the crew chapter](../../construction/21-equipage.md).
Straps remain surfaces without physical thickness. Hidden anchors, resting harnesses and the exact mechanism remain open.
This stage corrects visibility; it does not certify a complete reproduction of the real harness.

Clearances are calculated on parts before detail-level grouping, not from real measurements.
Validation: 172 tests passed, identical workbook reconstruction and 55 FR/EN pairs checked.


## Alpha.30 — Add strap thickness

Shoulder and lap straps are now closed volumes.
Each strap has two faces and side walls, which are the small surfaces along its edges.
Joints share vertices. No internal wall is added between segments.

Added thickness is 1 mm along the model’s longitudinal axis. It is not constant perpendicular to the curved surface.
This is a model estimate, not a dimension from manual K1–K3 or the photographs.
The clothing-side face stays in place. The added volume extends outwards.

![Solid front straps with retained open adjusters.](../../images/lot109/harness-front.jpg)

Compare with the [alpha.29 view](../../images/lot108/after-harness-front.jpg), taken with the same camera.
Thickness is barely visible at this distance; the capture does not measure it.

![Solid rear straps with retained routing and clothing.](../../images/lot109/harness-rear.jpg)

The exported-file test confirms eight closed straps at each detail level.
Each edge belongs to two opposing faces. Triangles have nonzero area and volumes point outwards.
Clothing-side points are retained within construction rounding.
The other 266 detailed parts and 56 simplified parts are unchanged.

Total crew triangles increase from 53,624 to 54,640 at high detail, and from 5,388 to 5,828 at low detail.
No frame-rate improvement is claimed. Static checks detect no crossings with the torso or pelvis.
Sampled clearances remain 1.33 mm and 7.04 mm. The earlier check limitations still apply.

[Alpha.30 geometry report](../../images/lot109/geometry.json) · [Alpha.30 cameras](../../images/lot109/report.json)

The complete workbook rebuild has no differences. The FlightGear session is closed.
Hidden returns, exact anchors and resting harnesses remain open in VIS-80.2.

Alpha.30 validation: 173 tests and four GitHub checks passed; archive and published digests verified.
