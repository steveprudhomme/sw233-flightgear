# 73 — Identify both release controls

[Français](../../construction/73-commandes-largage.md) · [Contents](README.md)

**Audience:** people who check the cockpit. **Goal:** distinguish front and rear controls before building them.
The release disconnects the tow cable. A cockpit handle operates a hook on the airframe.
The VIS-81 plan was committed as `e8e38bb`, before this research.

## What the manual confirms

The supplied maintenance manual shows installation **33100-5** on D44, PDF page 127.
Its parts list covers D45 to D48, PDF pages 128 to 131.

| Item | Part | Finding |
|---|---|---|
| 1 | R-16 knob, quantity 2 | The installation has two knobs |
| 2 and 3 | 1A100-1 rubber tube; 23141-6A knob/rod assembly | Front control in the drawing |
| 16 to 18 | 1A123-2 fairlead; 1A100-1 tube; 1B-114-1A-120 handle/cable assembly | Separate rear control |
| 28 | 3/32 × 7 × 7 cable | Diameter 3/32 in, approximately 2.38 mm; seven strands with seven wires each |

The item 28 dimension applies to that linkage. It does not specify the cable diameter in assembly 18.
D44 distinguishes the main hook from the optional hook near the centre of gravity.
It shows their connection: two handles do not mean two independent towing systems.
Hook variants depend on the serial number. Confirm the represented aircraft number before selecting these variants.
These pages do not dimension the knob diameter, travel or exact rear support position.
The small side view does not establish which cockpit side carries the mounting.

## Where the rear control belongs

The supplied flight manual adds this information: section **4.16**, printed page 22, PDF page 12.
The original page was checked: its extracted text incorrectly identified section 4.15.
It locates the front control at the centre bottom of the instrument panel.
It locates the rear control **at the top left of the front seat back**, viewed by a person facing the nose.
This reference establishes the side and backrest. It gives no exact station or diameter.
The source file is `FAA_Approved_Flight_Manual_SGS_233__DA1493E06B1D6.pdf`, revised 15 February 2022.
Its digest is stored in the [inventory](../../references/inventaire.md).

## What alpha.30 contains

![Front FlightGear view: a burgundy knob below the compass, in front of the instrument panel.](../../images/lot111/release-front.jpg)

The model contains `boule-largage` and `tige-largage`. These are the two parts of the front control.
The knob spans 61 mm along x and 66 mm along y and z.
The rod spans 49 mm along x and has an 18 mm diameter.
These values describe the mesh. They are not manufacturer dimensions.
The [initial panel recipe in French](../../construction/02-maillage.md) explains their estimate from the C-FYLP photograph.

![Forward view from the empty rear cockpit: the front backrest hides the lower instrument panel.](../../images/lot111/release-rear.jpg)

This view alone cannot prove that a hidden part is absent.
The group survey and recipe confirm that no separate rear control has been built.
Both front parts are static: this stage validates no release action.
Both captures come from FlightGear; the session is closed.

[Part survey](../../images/lot111/survey.json) · [Camera settings](../../images/lot111/report.json)

## Build the next stage from identified references

1. Place the control at the top left of the front seat back, following the flight manual.
2. Build its support using items 16 to 18 on D44; then check an identifiable close-up.
3. Separate confirmed dimensions from estimates.
4. Build the knob, tube and guide as separate parts.
5. Check access and clearances from the rear cockpit in FlightGear.

The obscured red and white object in DET-06 still has no confirmed function.
This research confirms the rear installation but does not identify that object as its handle.
Documentary identification has advanced; rear construction, travel and interaction remain open.
Version **0.1.0-alpha.30** is retained, with no geometry change.
Original manual pages and photographs stay local; they are not redistributed with this report.


## Build the rear handle — alpha.31

The maintainer visually accepted the moulding. The construction plan was committed as `2550850`.
The new control contains four volumes: knob, tube, guide and support.
Its centre is at x = 1.775 m, y = −0.305 m and z = 0.150 m in construction coordinates.
The x axis points aft, y right and z up.
The estimated 66 mm diameter matches the front knob: D45 gives the same R-16 reference for both controls.
That shared reference supports a common size but does not confirm the 66 mm value.
The tube has an estimated 14 mm diameter. The simplified guide has a 24 mm outside diameter.
The support remains simplified; its fasteners, hidden cable and travel are not reproduced.
The parts remain static. No towing action is added.

![Burgundy rear handle at the top left of the front seat back in FlightGear.](../../images/lot112/release-rear.jpg)

The view faces the nose from the empty rear cockpit.
All four volumes are closed and have nonzero faces.
The check detects no proper crossings with cushions or occupants at either detail level.
It excludes tangencies and does not prove the absence of all hidden containment. Joins between the four new parts are intentional.
Other airframe groups are unchanged. FlightGear is closed after capture.

[Geometry survey](../../images/lot112/geometry.json) · [Native camera](../../images/lot112/report.json)

The full recipe is in [the French mesh lesson](../../construction/02-maillage.md).
Actual measurements, comparison with an identifiable close-up and interaction remain to be completed.

Published: [alpha.31](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/v0.1.0-alpha.31), revision `1ffdaa5`. 174 tests, four GitHub checks and four published asset digests verified. The image above comes from the published package; session closed. Geometry matches the candidate, with panel materials finalized during packaging.

Next: [functional release at both seats](74-largage-fonctionnel.md), alpha.32.
