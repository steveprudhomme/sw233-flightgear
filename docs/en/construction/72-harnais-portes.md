# 72 — Make worn harnesses visible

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
