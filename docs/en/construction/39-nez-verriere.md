# 39 · Revise the nose and canopy

[Français](../../construction/39-nez-verriere.md) · English

**Audience:** people comparing the model with the manual and photographs.
**Goal:** separate the closed shell from its handle and bring the glazing curve closer to the drawing.
**Prerequisites:** Python with Pillow for the overlay; FlightGear for the native view.

## Understand the corrections

The previous shell extended too far forward in the A12 alignment.
The maintainer identifies the small cylinder as a handle for moving the nose on the ground. It is a separate part.
The candidate therefore closes the shell behind this cylinder. The model object is named `poignee-nez`.
Handle length and diameter remain estimates: no manufacturer dimension was found.
The maximum shell setback is 0.174 m; it gradually decreases toward the windscreen.
The cylinder is 0.20 m long, partly inside the shell; its diameter is 0.024 m.
These values are model parameters, not measurements taken from the aircraft.

The canopy rose too early. Each section crown also shifted rearward.
This shift is removed. The curve follows estimated A12 points, with a small crown bulge near the wing.
The nose cover and glazing share the same crown at their junction. Frames follow the rebuilt glazing.
Wheel centres, drawing scale and rotation remain identical to the previous comparison.

## Compare both versions

1. Open the [previous profile](38-profil-arriere.md).
2. Compare the shell tip with the new image.
3. Follow the curve from the nose cover to the wing.

![A12 overlay: closed shell behind the handle, with the canopy curve rising gradually toward the wing.](../../images/lot62/a12-profile-en.png)

*Figure 1 — Alpha.7 candidate. Pink: shell and handle; blue: glazing; brown: wings.*

To rebuild the comparison from the project folder:

```powershell
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/comparaison-nez
```

The result must retain both wheel references. Do not stretch the drawing to hide a difference.

## Check in FlightGear

![Native view of the alpha.7 candidate, with a closed nose, separate handle and closed canopy.](../../images/lot62/crew-confirmed-0.jpg)

*Figure 2 — Perspective view in FlightGear 2024.1.7. Lighting limits the visibility of dark details.*

![Open canopy on the same candidate, showing occupants and frames attached to the glazing.](../../images/lot62/crew-confirmed-100.jpg)

*Figure 3 — Forced opening for geometry inspection; this does not permit opening in flight.*

All 14 native control checks pass. Captures cover closed, intermediate and open positions.
The session created for these checks is closed. The [native report](../../images/lot62/crew-confirmed.json) identifies the package used.

## Keep limitations visible

The silhouette remains a candidate for comparison with photographs. Visual acceptance remains open.
The absolute origin and endpoints of the manufacturer overall length still need cross-checking.
Separating the handle explains the shell setback; it does not establish that part’s dimensions.
A12 is a weight-and-balance drawing. Estimated point-picking uncertainty is approximately 0.036 m.
The central wing junction, reflections and livery still need corrections.
The [alignment report](../../images/lot62/registration.json) preserves the hashes and references used.

**Working version:** 0.1.0-alpha.7. No official release or complete dimensional conformity is claimed.
Beginner reading trial and published-page accessibility audit: not performed.

All 122 local tests pass, including tutorial reconstruction and shell closure.
