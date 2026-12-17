# 53 — Clear the dive brakes from the wing skin

[Français](../../construction/53-peau-aerofreins.md)

**Goal:** check the wing transitions and movement of all four dive brakes.
A dive brake is a panel that extends to increase air resistance.
The advance plan is commit `43fcfc9`. This correction prepares alpha.17.

## Keep the J1 dimensions

![Both transitions enlarged: black A1 drawing, brown model outline, red landmarks and green graphic margin.](../../images/lot79/overlay/wing-transitions-en.png)

J1 places the start of taper at 135.5 inches, or 3.4417 m from the centre.
The model retains this station, the 60-inch and 30-inch chords, and the 9-inch setback.
The A1 overlay still shows a longitudinal difference of 7.2 to 7.4 cm.
The conservative graphic margin is approximately 8 cm in each direction. This is not a manufacturer tolerance.
A lateral difference also reaches approximately 8 cm on the right side.
These close-ups therefore do not prove a perfect match.

A1 is used for shape comparison. The explicit J1 dimensions take priority.
Moving the transition to follow every pixel would lose this dimension.
Absolute incidence, dihedral and the NACA section still need separate checks.
Separate ailerons still need construction.

## Correct actual penetration

The alpha.16 mesh check finds dive brakes partly buried in the wing.
Large skin faces connect only three sections.
They do not follow the twist between these sections closely enough.
Twist is the change in section angle along the wing.

Alpha.17 adds intermediate sections with a maximum spacing of 0.25 m.
Dive-brake edges also become section boundaries.
Dimensioned stations remain in place. This correction does not change flight parameters.

| Closed panels | Smallest gap before | Smallest gap after |
|---|---:|---:|
| Upper, left and right | −3.37 mm | +0.38 mm |
| Lower, left and right | −3.92 mm | +0.39 mm |

A negative value means that the panel enters the skin.
The check uses 612 points per panel and both possible diagonals of four-corner faces.
No tested point remains buried. The largest measured gap is 1.29 mm.
This sampling does not prove the absence of all continuous collisions.
The small gap is a visual model allowance, not a manufacturer dimension.

## Check the panels in FlightGear

1. Load alpha.17.
2. Observe both upper panels with the dive brakes retracted.
3. Extend the dive brakes halfway.
4. Extend the dive brakes fully.
5. Compare the upper and lower panels.
6. Retract the dive brakes.
7. Close FlightGear after the check.

![Native view of the closed upper panels after skin refinement.](../../images/lot79/native/upper-0.jpg)

![Same view with both upper panels extended.](../../images/lot79/native/upper-1.jpg)

![Oblique view of the illuminated underside with both lower panels extended.](../../images/lot79/native/lower-oblique-1.jpg)

The panels retain J1 stations from 75.5 to 120 inches.
Their width is 5.5 inches above and 4 inches below.
A2 gives 85° ± 5° above and 75° ± 5° below.
The model retains the central values. J38 shows the linked controls of both panels on each wing.

Captures use FlightGear 2024.1.7 with a null flight model.
Positions 0, 0.5 and 1 are imposed on the animation property.
The glider is inverted to illuminate its underside. This does not represent a flight test.
Both processes created for these views are closed.
These captures do not validate keyboard control or aerodynamic forces.

## Rebuild the checks

```powershell
python -m tools.outline_audit --output docs/images/lot79/overlay
python -m tools.dive_brake_audit --output docs/images/lot79/after-clearance.json
python -m unittest discover -s tests -p test_dive_brakes.py
```

The complete suite passes 144 tests. The tutorial rebuild produces the same sources.
The [before](../../images/lot79/before-clearance.json) and [after](../../images/lot79/after-clearance.json) reports retain measurements and hashes.
Panels still have no thickness, cut-out wells or detailed control rods.
These limits remain open; checking all four panels does not complete their full reproduction.
