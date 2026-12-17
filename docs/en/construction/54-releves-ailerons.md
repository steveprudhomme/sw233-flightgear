# 54 — Measure the ailerons before splitting the wing

[Français](../../construction/54-releves-ailerons.md)

**Goal:** find the aileron dimensions and record the current response.
An aileron is a moving part at the rear edge of a wing. It helps the glider bank.
This page prepares VIS-78. The prior plan is commit `40a675e`.
The model remains at alpha.17 during this survey. No part or flight control changes yet.

## Read the written dimensions

![J1 drawing: aileron stations, widths, hinge line and total area.](../../images/lot71/manual-j1.png)

A station gives a distance from the aircraft center, along the wing.
Chord is the distance between the front and rear edges of a section.
The following values come from J1, PDF file page 236.

| Landmark | Inches | Meters |
|---|---:|---:|
| Aileron start | 162 | 4.1148 |
| Aileron end | 296 | 7.5184 |
| Length per wing, calculated by subtraction | 134 | 3.4036 |
| Width at the start | 12.45 | 0.31623 |
| Width at the end | 7.15 | 0.18161 |

The outline is a trapezoid. Its area is the length multiplied by the average of the two widths.
For both wings, the rounded widths give **18.2389 square feet**.
J1 and A2 give **18.24 square feet**. The 0.0011-square-foot difference agrees with dimension rounding.

The widths place the hinge at approximately **77.5% of the chord**, measured from the front edge.
Calculation checks this reading: the width differences remain below 0.11 mm.
Thus, do not interpret “77.5” as a rotation angle.
This numerical agreement does not specify a manufacturing tolerance.

## Identify the assemblies

J48, PDF page 283, shows an inboard assembly and an outboard assembly for each side.
J50 and J52 describe their skins, spars, hinges and reinforcements.
J44 shows the control lever and linkage. J2 locates the wing stations.

The split must account for these assemblies.
Joint width, hinge details and their connection to the section still need investigation.
One large plate per wing would not reproduce all these details.
The drawings remain the reference; revise the splitting plan before implementation.

## Keep the image overlay comparison

![Alpha.17 overlaid on A1: purple dive brakes exist, but the ailerons remain part of the brown wing skin.](../../images/lot79/overlay/a1-top-overlay.png)

This overlay, retained from workshop 53, represents the current mesh.
The report finds **no separate aileron object**.
The comparison after splitting must preserve the neutral outer outline.
The front view uses the complete half-wing in the drawing because the other half is truncated.
An overlay does not replace checks of written dimensions or movement.

## Measure the current response

A2, PDF page 9, gives **38° ± 2° up** and **18° ± 2° down**.
The alpha.17 model applies **20.05° in both directions** at full command.
These angles exist in the simulation, but no moving part displays them yet.

The survey uses JSBSim 1.2.3 at 50 knots, 5,000 feet and 970 pounds.
Each trial starts from the same trimmed glide. The command is held for two seconds, without an autopilot.
In the results, a positive aileron angle means that the trailing edge moves down.

| Normalized command | Left aileron | Right aileron | Bank after two seconds |
|---|---:|---:|---:|
| −1 | −20.05° | +20.05° | −17.50° |
| −0.2 | −4.01° | +4.01° | −3.51° |
| 0 | 0° | 0° | 0° |
| +0.2 | +4.01° | −4.01° | +3.51° |
| +1 | +20.05° | −20.05° | +17.50° |

Demands of −5 and +5 reach the same limits as −1 and +1.
All calculated states remain finite during these seven trials.
The [initial report](../../images/lot80/before.json) preserves precise values and fingerprints of the checked files.
These results describe the current simulator. They are not manufacturer performance data.

## Repeat the survey

**Requirements:** Python with the project development dependencies, including JSBSim, NumPy and Pillow.

1. Open a terminal in the repository folder.
2. Run this command.

```powershell
python -m tools.aileron_audit --flight --output build/vis78/releve.json
```

3. Open `build/vis78/releve.json`.
4. Compare the angles and fingerprints with the initial report.

Without `--flight`, the survey records only dimensions and the mesh inventory.
This step does not open FlightGear. Visual checks will follow the creation of moving parts.
The next correction must coordinate geometry, textures, displayed angles and simulated forces.
