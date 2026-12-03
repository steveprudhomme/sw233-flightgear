# 37 · Correct the nose and skid

English · [Français](../../construction/37-nez-patin.md)

**Audience:** model reviewers. **Goal:** compare the nose, sill and skid against drawing A12.

## Before starting

Have the project, Python with Pillow, and FlightGear for native verification available.
The skid is the shoe beneath the nose. The sill is the lower edge of the canopy.

## Understand the correction

Drawing A12 guides the silhouette. Pages H20 to H22 show skid variants and their supports.
Page H21 specifies four blocks. It does not provide every dimension needed for this reconstruction.
The following values are therefore model estimates, not manufacturer dimensions.

| Item | Model correction |
|---|---|
| Nose | Raised floor and upper surface; refined front curve |
| Start of glazing | Position x moved from 0.70 m to 0.95 m |
| Front sill | Height z of 0.28 m at the start of glazing |
| Skid | Curved shoe from x = 0.60 m to x = 2.25 m |
| Shoe section | Width 0.10 m; thickness 0.018 m |
| Supports | Four blocks meet the hull |
| Ground contacts | Six points follow the underside of the shoe |
| Front pilot feet | Raised by 0.13 m; pelvis, head and hands retained |

Coordinate x runs aft; z runs upwards. Both use the model coordinate system.
Overall length, span and wheel stations remain unchanged.
The foot adjustment is a posture estimate. It does not validate rudder pedal placement.

## Compare the images

1. Open the comparison before correction in [workshop 36](36-comparaison-a12.md).
2. Examine the following overlay using the same references and scale.
3. Follow the sill and the shoe beneath the nose.

![Overlay after correction: the raised sill and curved skid follow the black drawing more closely; the rear upper hull and fin still differ.](../../images/lot58/a12-profile-en.png)

*Figure 1 — Mesh projection after nose and skid correction. This image is not a FlightGear screenshot.*

To recreate the comparison from the project folder:

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-patin
```

## Check pilot references

A12 places pilot centres of gravity at stations 43.80 and 74.70 inches.
Using the current wing leading edge as reference, their x positions are 1.417484 m and 2.202344 m.
These references help check the general arrangement. They do not directly define seat contours.
Pilot mass positions in the flight model still require a common-origin review.
This stage changes no pilot mass or physical station.

## Check and correct

All 122 local tests pass, including tutorial reconstruction and occupant clearances.
The five ground-contact tests pass with the curved shoe.
Native tests and images are recorded after checking the complete package.

If the result differs, rebuild the package from the tutorial recipes.
Do not directly edit the generated mesh to conceal a discrepancy.
The nose still extends slightly beyond the drawing after wheel alignment. The rear fairing and fin still need correction.
Visual acceptance of the complete model remains open.

## Find the evidence

- Supplied maintenance manual: A12, PDF page 20; H20 to H22, PDF pages 229 to 231.
- [Alignment method and uncertainty](36-comparaison-a12.md): estimated four-pixel picking uncertainty.
- [Overlay parameters](../../images/lot58/registration.json).
- Recipes: `tools/airframe_geometry.py`, `tools/crew.py` and workshops 02, 03, 04, 20, 21 and 24.

**Working version:** 0.1.0-alpha.5. This is not an official release.
Beginner reading trial and published-page accessibility audit: not performed.

## Observe in FlightGear

![Corrected model profile in FlightGear; the curved skid sits beneath the nose.](../../images/lot58/native-after.jpg)

*Figure 2 — Alpha.5 package in FlightGear 2024.1.7. The native view includes perspective.*

![Open canopy in FlightGear with both occupants visible.](../../images/lot58/crew-confirmed-100.jpg)

*Figure 3 — Forced open position for geometry inspection. This elevated capture does not demonstrate permitted in-flight opening.*

All 14 native control assertions pass. Thirty views check five static canopy positions.
In this session without flight dynamics, missing masses hid the characters despite their enabled display setting.
Two supplementary captures set the masses and confirm both occupants are present.
These images measure neither opening duration nor physical balance.
The FlightGear processes created for these captures were closed.

### Rolling test

Bench case 2 uses a longitudinal slope of −25 degrees. It does not represent a usable runway.
The test records 180 samples: 105 with measured contact and 75 airborne; no fallback calculation was used.
Calculated tyre residual stays between −0.00000061 m and 0.00000021 m during measured contact.
This residual checks visual tyre alignment; it does not measure actual terrain or skid accuracy.
[Results](../../images/lot58/rolling-results.json) and [configuration](../../images/lot58/rolling-case.json). The session is closed.
