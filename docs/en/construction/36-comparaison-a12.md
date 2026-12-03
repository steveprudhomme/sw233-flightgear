# 36 · Compare the profile with manual drawing A12

English · [Français](../../construction/36-comparaison-a12.md)

**Audience:** model reviewers. **Goal:** identify shape differences without stretching either image.

## Prepare the comparison

Use Python, Pillow and the project. An orthographic projection shows the model from the side without perspective.
This image uses the FlightGear mesh. It is not a simulator screenshot.

The source is printed page A12, PDF page 20 of the supplied maintenance manual.
The drawing belongs to the weight-and-balance example for aircraft no. 369, dated February 27, 1975.
The maintainer confirmed this profile as the visual reference on December 3, 2026.
Written dimensions take precedence over distances measured on the drawing.

## Reproduce the image

From the project folder, run:

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-a12
```

Open `a12-profile-en.png` in the output folder.
The `registration.json` file records anchors, scale, rotation and input hashes.
A hash identifies the exact input file.

![Three side views: manual, mesh and overlay. Both wheel centres act as shared anchors.](../../images/lot57/a12-profile-en.png)

*Figure 1 — Before VIS-58 correction. Pink: skin, skid, gear and tail; blue: glazing; brown: wings.*

## Understand alignment

The main-wheel centre is anchor 1. The tail-wheel centre is anchor 2.
The program applies the same scale in every direction.
It rotates and translates the projection until both anchors coincide.
It does not move any part in the model.

The initial alignment gives 110.96 pixels per metre and an image rotation of −3.36 degrees.
This rotation describes alignment; it does not certify the real aircraft attitude.
Drawn wheel centres are picked manually, with an estimated four-pixel uncertainty.
That corresponds to about 3.6 cm at this scale, before any scan distortion.
This is not a manufacturer tolerance.

## Read pilot references

A station is a distance from the common Sta.0 reference.

| Reference | Manual station | Current model x position |
|---|---:|---:|
| Front pilot centre of gravity | 43.80 inches | 1.417484 m |
| Rear pilot centre of gravity | 74.70 inches | 2.202344 m |
| Wing-root leading edge | 66.34 inches | 1.990000 m |

These positions use the current wing leading edge as the reference.
The pilot centres of gravity are 0.78486 m apart.
They do not directly locate the backrest, pelvis or head.
Check those features against photographs before moving the occupants.

## Observe differences

![Overlay detail: the model nose is rounder, the sill lower and the skid shorter than the drawing.](../../images/lot57/a12-canopy.png)

*Figure 2 — Detail before correction. Black outlines belong to the manual.*

The model nose extends farther forward and has a different curvature.
The canopy sill appears lower. The upper rear fairing also needs revision.
The current skid is a straight rod; its length, position and curvature need correction.
The fin outline differs. The wheels coincide by construction: this does not validate their diameters.

Projected groups are listed in the registration file.
Textures, occupants, small accessories and animations are omitted.
Terrain-dependent tyre correction is not applied in this static projection.

## Check the result

Three automatic tests check alignment, preserved proportions and rejection of coincident anchors.
The image alone validates neither undimensioned geometry nor flight behaviour.
The next stage, VIS-58, corrects shapes and checks them in FlightGear.
Acceptance of the revised silhouette remains open.

**Working version:** 0.1.0-alpha.4, stage VIS-57. This comparison is not a new release.

## FlightGear check

![Native profile of the model before correction in FlightGear.](../../images/lot57/native-before.jpg)

*Figure 3 — FlightGear 2024.1.7, isolated package, before correction. This view includes perspective.*

The second launch method produced the capture. The first attempt stopped during loading.
The owned process was closed after capture; no FlightGear process remained at the check.
The local suite passed 120 tests. All thirteen tracked document pairs pass the translation check.
