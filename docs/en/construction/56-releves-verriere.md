# 56 — Compare the canopy before another correction

[Français](../../construction/56-releves-verriere.md)

**Goal:** compare proportions and identify the limits of the opening check.
This page is for contributors who compare the model with drawings and photographs.
The advance plan is commit `aab2f11`. The model stays at **alpha.18**; this survey moves no parts.

## Choose the correct drawing

Manual section E separates the door, rear window, canopy and wing junction covers.
E15, PDF page 149, shows the canopy applicable to aircraft 70 and later.
E16, page 150, names the parts. The serial number and modifications of C-FYLP still need confirmation.

E15 distinguishes the glass, lower frame, sloping rear frame and closing mechanisms.
Neither page gives external canopy dimensions.
Circled numbers identify parts; they are not measurements.

![E15 canopy drawing with top view, side view and mechanism details.](../../images/lot81/manual-e15.png)

## Compare shape without inventing a dimension

The E15 overlay uses two lower frame corners.
One uniform scale and one rotation align them with model corners.
Width and height are never stretched separately.
Because the scale comes from the model, this alignment compares proportions; it does not validate actual dimensions.
Blue represents the glazing only. Black lines also include frame parts.

![E15 profile and blue alpha.18 glazing overlay: similar curve, with differences near the crown and front edge.](../../images/lot81/survey/e15-canopy-en.png)

The main curve follows this drawing fairly closely with this alignment.
The blue crown extends slightly above the rear junction. The model front edge remains more vertical.
These differences do not yet justify a measured shift: the frame, drawing and alignment introduce uncertainty.
The maintainer's annotated photograph also requires a small crown bulge. Retain that additional reference.

A1 and A12 comparisons keep their earlier anchors.
A1 uses the wings for the top view. A12 uses the two wheel centres.
These independent alignments avoid conclusions based only on a drawing fitted to the canopy itself.

![A12 overlay: blue glazing, pink hull and brown wings.](../../images/lot81/profile/a12-canopy.png)

## Locate the rear occupant

| Model landmark | Reading | Interpretation |
|---|---|---|
| Central glazing | x from 1.99 to 2.49 m | Its end is at 32.8% of the nominal 1.524 m chord. |
| Moulded backrest | x from 2.42 to 2.486 m | Near the glazing end; these are model dimensions. |
| Strut envelope | x from 2.322 to 2.530 m | The backrest lies in this range; this does not prove precise photographic alignment. |
| Moving glazing crown | x = 1.864 m; z = 0.815 m | The bulge precedes the junction at x = 1.99 m. |
| Central glazing crown | z = 0.858 m | This is separate from the moving glazing crown. |

Model coordinates use x aft, y right and z up.
A12 balance stations do not locate the backrest.
The rear pilot reference is 8.36 inches behind the leading edge, or 0.212344 m.
The request to align with the strut remains a photographic check, not a new manufacturer dimension.

## Check five positions in FlightGear

The bench archives 30 captures: three views, five positions and two occupant display states.
Positions are 0, 25, 50, 75 and 100%.
The sheets below crop captures; they do not change the displayed geometry.
“Occupants: 1” means their display is enabled, not that only one person is present.

![Five canopy positions from outside, first without occupants and then with both occupants.](../../images/lot81/native/exterieur-sequence.jpg)

![Five positions from above; central glazing and rear occupant remain under the wing junction.](../../images/lot81/native/dessus-sequence.jpg)

Accepted views show the expected surfaces and occupants.
They cannot certify all clearances between parts.
The internal view mainly shows the front side rim; it does not validate the entire rear occupant space.
VIS-79D therefore stays open for targeted close-ups and a geometric contact check.

All 14 controller assertions pass, including airborne refusal and repeated commands.
These assertions impose test conditions; they are not real flight measurements.
Captures then impose positions: they do not measure motion duration.
The [native report](../../images/lot81/native/canopy-report.json) records positions, hashes and conditions.
All FlightGear processes from this session are closed.

## Correct the bench before accepting images

The null flight model did not supply JSBSim angles or occupant masses.
Some initial captures lost surfaces or showed no occupants. Those captures are rejected.
The repeated test sets four angles to zero and supplies display masses of 170 and 150 pounds.
These values serve the visual test only; they do not validate loading.
The controller also restores an absent property without writing an invalid null value.
The bench now rejects undersized images, such as captures from a minimized window.

## Repeat the survey

```powershell
python -m tools.canopy_survey --output build/canopy-survey
python -m tools.manual_overlay --scan docs/images/lot57/manual-a12.png --output build/canopy-a12
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/canopy-a1
```

For the native bench, use a dedicated SW233 session with `--fdm=null` and `--httpd=18289`.
Keep the window visible, at least 1000 × 600 pixels. Use a new output directory.
The following commands set static values and then capture the views.

```powershell
python -m tools.flightgear tools/canopy-fixtures.nas --port 18289
python -m tools.canopy_bench build/canopy-native --port 18289
```

Close the session after checking. Do not apply these static values to a JSBSim flight.
The [proportion report](../../images/lot81/survey/canopy-survey.json) records anchors and hashes.
The DITA PDF manual does not yet include this Markdown workshop.
