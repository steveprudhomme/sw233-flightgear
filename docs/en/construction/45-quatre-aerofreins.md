# 45 — Open the four dive brakes

[Français](../../construction/45-quatre-aerofreins.md)

Version 0.1.0-alpha.11 has two upper panels and two lower panels.
A dive brake increases air resistance. Here we correct its visible parts; flight coefficients remain unchanged.

## Use the manual dimensions

[Workshop 44](44-aerofreins.md) retains the diagnostic and drawings J1 and J38.
Each panel occupies spanwise stations 75.50 to 120 inches: 1.9177 to 3.048 m.
Its length is thus 1.1303 m. Its width is 0.1397 m above and 0.1016 m below.

The upper hinge is 29 inches behind the leading edge, or 0.7366 m.
Below, the selected reading of J1 places the aft hinge at 28.05 inches, or 0.71247 m.
This second dimension combines the spar’s 18 inches and the panel’s 10.05 inches.
J38 confirms shared control through rods and a tube. This control detail is not yet reproduced.

Height follows the current wing skin. An estimated 1 mm visual clearance prevents overlapping surfaces.
The axis follows both hinge endpoints, including their small height difference.
The upper panel opens about its forward edge; the lower panel opens about its aft edge.
A2 gives 85° ± 5° and 75° ± 5°, respectively. The model uses the central values.

## Compare positions

1. Observe the closed panels in the first image.
2. Compare with the second image, captured after opening.
3. Repeat the comparison for the underside.

![Native close view: the upper panels are closed on the wings.](../../images/lot71b/upper-closed.jpg)

![Same native view: both upper panels stand above the wings.](../../images/lot71b/upper-open.jpg)

![Lit underside of the inverted model: lower panels are closed and partly hidden by the struts.](../../images/lot71b/lower-closed.jpg)

![Same lit underside: the lower panels have rotated outwards from the wing.](../../images/lot71b/lower-open.jpg)

The inverted position only lights the parts. It does not represent a flight test.
The first underside views were too dark to verify movement clearly.

## Check the recipe

From the repository root:

```powershell
python -m unittest discover -s tests -p test_dive_brakes.py
python -m unittest discover -s tests -p test_livery_surfaces.py
```

Three tests check dimensions, symmetry and axes. Twelve tests check paint, grid and their animations.
Tutorial reconstruction produces the same sources as the repository.

Native sessions use FlightGear 2024.1.7 with a null flight model.
Positions 0, 0.5 and 1 are imposed on `fdm/jsbsim/fcs/speedbrake-pos-norm`.
Position 0 closes the panels; 1 fully opens them. Paint and grid use the same axes.
This check does not validate keyboard or joystick control.
Processes created for these tests are closed; their exit code 1 follows the requested termination after capture.

## Retain the limitations

The panels remain sheets without thickness. Cutouts, detailed hinges and rods still need to be built.
The wing skin does not yet have cut recesses below the panels.
The wing profile, twist and overall incidence remain those of the previous version.
Wing, aileron, fairing and canopy corrections remain open in VIS-71.
No global accessibility audit or beginner reader test is claimed.

The complete suite has 136 passing tests in 56.021 seconds.
