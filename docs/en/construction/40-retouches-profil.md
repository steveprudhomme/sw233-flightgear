# 40 · Refine the annotated areas

[Français](../../construction/40-retouches-profil.md) · English

**Audience:** people checking the model profile.
**Goal:** locate the six marked areas on the overlay and understand the adjustments.
**Prerequisites:** consult the [alpha.7 state](39-nez-verriere.md) and manual drawing A12, PDF page 20.

## Follow the adjustments

The nose-cover top rises locally by 0.035 m. The lower nose moves down in the marked area.
The correction decreases before the first skid support to prevent an intersection.
The central glazing rise changes from 0.018 to 0.065 m near the wing front.
It gradually returns to 0.018 m toward the wing rear. Glazing edges retain their junction.
These heights are visual model estimates, not manufacturer dimensions.

The belly also moves down by 0.02 to 0.04 m in the three areas of the second annotation.
The junction behind the skid follows the black line more closely. Skid and wheel positions remain unchanged.
The paint now covers the lowered shell. Package checks reject surfaces outside this coverage.

## Compare with the drawing

1. Open the [previous comparison](../../images/lot62/a12-profile-en.png).
2. Follow the upper and lower nose contours.
3. Observe the canopy-to-wing junction.
4. Follow the belly behind the skid and wheel.

![Alpha.8 overlay: nose cover, central glazing and belly contours brought closer to the black A12 drawing.](../../images/lot63/a12-profile-en.png)

*Figure 1 — Same scale, rotation and wheel centres as alpha.7. The drawing was not stretched.*

To rebuild the comparison:

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-retouches
```

The result must retain references 1 and 2 on the wheels.
The [alignment report](../../images/lot63/registration.json) gives hashes and an estimated picking uncertainty of 0.036 m.

## Check the candidate

![Alpha.8 candidate in FlightGear with the canopy closed and occupants visible.](../../images/lot63/crew-confirmed-0.jpg)

*Figure 2 — Native perspective view; compare profile details with figure 1.*

![Same candidate with the canopy open to inspect junctions and frames.](../../images/lot63/crew-confirmed-100.jpg)

*Figure 3 — Forced opening for inspection; permission to open in flight is not demonstrated.*

All 122 local tests pass, including tutorial reconstruction, shell closure and ground checks.
All 14 native canopy checks pass in FlightGear 2024.1.7. The created session is closed.
The [native report](../../images/lot63/crew-confirmed.json) identifies the tested package.

## Limitations

The complete silhouette remains subject to visual validation. A12 alignment does not replace measurements on the aircraft.
Reflections, livery and handle dimensions still need review.
Manufacturer height and absolute origin are not fully reconciled.

**Working version:** 0.1.0-alpha.8; no new official release.
Beginner reading trial and published-document accessibility audit: not performed.
