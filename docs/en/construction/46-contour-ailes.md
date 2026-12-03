# 46 — Restore the dimensioned wing outline

[Français](../../construction/46-contour-ailes.md)

Version 0.1.0-alpha.12 replaces an estimated outer section with a straight segment.
Dimensions come from drawing J1, PDF page 236 of the maintenance manual.

## Read the dimensions

Chord is the distance from the leading edge to the trailing edge of a wing section.

| Reference | Inches | Metres |
| --- | --- | --- |
| Start of taper | 135.50 | 3.4417 |
| Wing tip | 306 | 7.7724 |
| Inner chord | 60 | 1.524 |
| Tip chord | 30 | 0.762 |
| Leading-edge setback at tip | 9 | 0.2286 |

![A1 and alpha.12 overlay: straight outer outline; dive brakes shown in purple.](../../images/lot72/a1-top-overlay.png)

The model retains its longitudinal root position of 1.99 m. This position remains an estimate in the model reference frame.
The center area hidden by the fuselage is included in nominal area calculations, not in the visible panels.
The calculated area matches J1’s 219.48 square feet within 0.02 square foot.
This tolerance accounts for drawing rounding and mesh export precision.

## Compare in FlightGear

1. Observe the trailing edge in the top view.
2. Check both wing tips in the front view.
3. Compare the wheel attachments with the wing skin.

![Native top view: the outer wing portions follow straight segments.](../../images/lot72/top.jpg)

![Native front view: wings and tip wheels are present on both sides.](../../images/lot72/front.jpg)

The three native views cover top, bottom and front in FlightGear 2024.1.7.
The test session is closed. These perspective views support visual checks, not dimensional measurements.

## Check dimensions

```powershell
python -m unittest discover -s tests -p test_wing_planform.py
python -m unittest discover -s tests -p test_wingtips.py
python -m unittest discover -s tests -p test_dive_brakes.py
```

Two tests check stations, chords, setback, area and symmetry.
Existing tests check that wheels remain attached and dive-brake axes follow their panels.

## Limitations

Section heights remain estimates. The previous visual inclination is retained to isolate the outline change.
Incidences of 4°, 2.315° and 1°, dihedral and the NACA section still require application in a verified reference frame.
Separate ailerons and fairing and canopy corrections remain open.
Flight coefficients do not change. No new flight test or global accessibility audit is claimed.

The full suite passes: 138 tests, including tutorial reconstruction.
