# 44 — Check the dive brakes against drawing J1

[Français](../../construction/44-aerofreins.md)

A dive brake is a moving panel that increases air resistance.
The alpha.10 model has two upper panels. Lower panels and separate ailerons still need to be built.

## Read the comparison

1. Open the overlay below.
2. Find the two purple rectangles near the fuselage.
3. Compare their position with the black rectangles marked “DIVE BRAKE”.

![The purple model panels sit closer to the fuselage and leading edge than the black manual panels.](../../images/lot71/a1-top-overlay.png)

The previous comparison omitted the dive brakes. Adding them reveals an actual placement error.
This step corrects the comparison, not yet the model. The mesh remains at version 0.1.0-alpha.10.
No new FlightGear test is claimed for this diagnostic step.

## Record explicit dimensions

The maintenance manual provides dimensions on J1, PDF page 236.
A station here identifies a spanwise position on the wing drawing. One inch equals exactly 25.4 mm.

| Item | J1 dimension | Conversion |
| --- | --- | --- |
| Panel spanwise limits | Stations 75.50 to 120 inches | 1.9177 to 3.048 m |
| Length of each panel | 44.50 inches | 1.1303 m |
| Upper panel width | 5.50 inches | 0.1397 m |
| Lower panel width | 4 inches | 0.1016 m |
| Published total area | 5.88 square feet | Approximately 0.54627 m² |

The model currently uses spanwise limits of 0.98 to 2.13 m.
The comparison thus confirms that the panels must move towards the wing tips.
The four dimensioned rectangles total 5.8715 square feet. Do not change dimensions to remove this rounding difference.

![Drawing J1: stations, upper and lower panel dimensions, wing chords and angles.](../../images/lot71/manual-j1.png)

J1 also gives incidences of 4°, 2.315° and 1° at stations 2, 135.50 and 306 inches.
Incidence is the section angle in the manufacturer reference frame. Twist is its change along the wing.
The published dihedral is 1°30′: the wings rise slightly towards their tips.
These values must replace estimates after the model reference frame is checked.

## Check movement before the correction

Page A2 specifies 85° ± 5° for upper panels and 75° ± 5° for lower panels.
J38, PDF page 273, shows the panels and their connected controls.

![J38 assembly: upper and lower panels connected by rods and a control tube.](../../images/lot71/manual-j38.png)

1. Identify the hinges on J38.
2. Position the panels according to J1.
3. Check their closure on both faces of each wing.
4. Check their opening in FlightGear.
5. Close the test session.

Axes, cutout details and longitudinal placement still need verification before construction.
The marked wing outlines, canopy and fairings remain tracked in VIS-71.
A1 provides a shape comparison; its pixels do not replace J1 dimensions.
