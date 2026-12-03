# 38 · Join the wing to the rear fuselage

English · [Français](../../construction/38-profil-arriere.md)

**Audience:** model shape reviewers.
**Goal:** follow the straight upper rear fuselage line without opening a gap at the wing junction.

## Before starting

Have the project, Python with Pillow and the supplied manual available.
For native verification, also have FlightGear and its data available.
Chord is the distance between the wing leading and trailing edges.
Here, fin refers to the vertical tail outline, which is still combined with the rudder.

## Understand the choice

Drawing A12 shows an almost horizontal upper rear fuselage in its side view.
The previous model joined this surface to a wing trailing edge that appeared too high in the overlay.
Lowering only the fuselage would have separated the two surfaces.

The candidate therefore rotates the complete wings by 10 degrees in model coordinates.
This angle is a visual estimate from drawing A12. It is not a manufacturer-certified incidence.
The pages reviewed do not provide a sufficient angle dimension to confirm this value.
Flight-model aerodynamic settings remain unchanged.

The rotation preserves distances within each wing. The horizontal chord projection becomes shorter.
Maximum chord remains approximately 1.524 m; span remains 15.5448 m.
The fin follows an outline estimated from A12 and cross-checked against G1.
The horizontal tail trailing edge now establishes the overall length of 7.8486 m.

## Observe the correction

1. Open the [previous state](37-nez-patin.md).
2. Follow the upper fuselage line behind the wing.
3. Compare the top and trailing edge of the fin.

![A12 overlay after correction: the upper rear fuselage follows a straight line close to the drawing; the fin is taller with a closer outline.](../../images/lot60/a12-profile-en.png)

*Figure 1 — Alpha.6 mesh projection. Wheel centres and scale are identical to those in the previous workshops.*

To recreate this image from the project folder:

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-arriere
```

The result should show a continuous junction between the wing and upper rear fuselage.
If a break appears, check the package and recipe before changing the comparison drawing.

## Check related parts

Grey root covers and blue strips follow the rotated wing profile.
Strut attachments, dive brakes and their pivots also follow this correction.
Wingtip wheels and their ground contacts move together.
The lower fuselage, skid and centres of both central wheels remain unchanged.

![Alpha.6 model in FlightGear with a closed canopy and both occupants visible.](../../images/lot60/crew-confirmed-0.jpg)

*Figure 2 — Native view in FlightGear 2024.1.7. This view includes perspective.*

![Same model with an open canopy and continuous wing-to-central-glazing junction.](../../images/lot60/crew-confirmed-100.jpg)

*Figure 3 — Forced open position for geometry inspection. This view does not demonstrate permitted in-flight opening.*

All 122 local tests pass. Tutorial reconstruction produces the same sources.
Tests check closed surfaces, actual chord length and contacts beneath the exported tyres.
They also check that wheel attachments cross the wing skin.
All 14 canopy-control assertions pass in FlightGear.
Three native views show the canopy closed, halfway open and fully open, with occupants visible.
The session created for these captures is closed.

The 25-degree ramp run contains 180 samples: 104 in contact and 76 airborne.
No fallback calculation occurred. The visual tyre residual stays between −0.00000061 and +0.00000021 m.
This residual measures calculated alignment, not the actual physical accuracy of the tyre. The rolling session is closed.

## Keep limitations visible

The manufacturer overall height of 2.8321 m still requires a defined attitude and measurement endpoints.
The nose still extends beyond the aligned drawing. The absolute longitudinal origin remains unconfirmed.
A projection of complete wings can obscure their exact root profile.
The rudder is not yet separated from the fin in this mesh.
The complete silhouette, reflections and texture junction still need visual acceptance.
No complete dimensional conformity is claimed.

## Find the references

- A12, PDF page 20: profile and stations. A1, PDF page 10: general arrangement.
- C1, PDF page 52: structure and stations; the drawing does not describe the complete outer skin.
- G1, PDF page 180: vertical tail variants; outline dimensions remain estimated.
- [Alignment and hashes](../../images/lot60/registration.json).
- [Native report](../../images/lot60/crew-confirmed.json).

**Working version:** 0.1.0-alpha.6; no new official release.
Beginner reading trial and published-page accessibility audit: not performed.

[Relevé du roulage / Rolling measurements](../../images/lot60/rolling-results.json).
