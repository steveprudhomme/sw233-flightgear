# 35 · Recognize the wheels under the wings

[Français](../../construction/35-roues-aile.md) · English

**Audience:** beginners with help. **Goal:** find the six parts of each wheel assembly and understand how it touches the ground.

## Before you begin

Have the project, Python and FlightGear 2024.1.7 available. Know how to open the glider with the usual launcher.
Read the [manual and photo survey (French)](../../references/roues-aile-lot56.md).

## Understand the parts

The spring has a round coil. Its leg slopes down toward a bracket.
The bracket carries the tyre, its central hub and its axle.
Maintenance-manual pages H18–H19 describe this assembly as part number 33208D-27.
Those pages do not provide its dimensions. The measurements used here remain estimates.
The model tyre is 9 cm in diameter and 3 cm wide.

![Wheel assembly diagram showing the spring coil, sloping leg and tyre.](../../images/lot56/schema-en.png)

*Figure 1 — Diagram generated from the mesh, the points and faces that form the model. It is neither a FlightGear capture nor a manufacturer’s dimensioned drawing.*

## Observe both sides

1. Open the glider in FlightGear.
2. Select an outside view.
3. Look under each wing tip.
4. Find the coil, leg, bracket, tyre, hub and axle.
5. Close the test session after observing it.

![Close view of the left wheel in FlightGear, with its spring coil and sloping leg under the wing.](../../images/lot56/roue-gauche.jpg)

*Figure 2 — Native left-side view. The glider is held still above the ground to inspect the parts.*

![Close view of the right wheel in FlightGear, with the tyre beneath its bracket.](../../images/lot56/roue-droite.jpg)

*Figure 3 — Native right-side view. The wing’s shadow makes the colours harder to distinguish.*

**Expected result:** find the same assembly on both sides. The coil joins the leg; it does not float on its own.
The close views confirm the parts and their outlines. They do not prove ground contact.

## Check contact

A contact point tells the flight calculation where the ground touches the glider.
The old point was at the wing tip. It allowed the new wheel to pass through the ground.
Both points now follow the bottoms of the modelled tyres.
Spring stiffness and friction remain simulation choices, without manufacturer measurements.

For a code contributor, run these commands from the project root:

```powershell
python -m unittest discover -s tests -p test_ground.py
python -m unittest discover -s tests -p test_wingtips.py
python -m tools.ground_bench --output bilan-roues.json
```

**Expected result:** no failed tests. The tests compare contact with geometry, check symmetry and observe the resting glider.
The report also includes two movement trials on flat ground.
The existing test’s ground-penetration limits remain unchanged.
The four flat-ground trials give a final bank angle near 10.18 degrees.
Trials starting at 5 knots stop after about 2.5 m.
The rigid wing-tip tyre still overlaps the theoretical ground plane by about 4.7 mm.
The spring does not yet bend visually. This result does not represent manufacturer precision.

![Right wheel resting on the runway in FlightGear; the spring remains rigid.](../../images/lot56/appui-droit.jpg)

*Figure 4 — Right-side support observed at CYJN with flight calculations active, then frozen for capture. The camera follows the aircraft’s bank angle.*

The [native record](../../validation/roues-aile-natif-lot56.json) preserves the bank angle and final speed.
Speed is practically zero. The native trial does not measure the remaining overlap of a few millimetres.
Both sides are tested by calculation; only right-side support has this native close view.
The FlightGear session was closed after capture.

## Correct problems and find the evidence

If a wheel is missing, check that FlightGear loads the rebuilt package.
If it passes through the ground, check both the mesh and the physical coordinates.
Do not move only the image to hide a contact problem.

The [four ground-trial reports](../../validation/roues-aile-sol-lot56.json) preserve the values calculated by JSBSim.
The [source survey (French)](../../references/roues-aile-lot56.md) distinguishes manual references from estimates.
The photos show different bracket colours; the selected paint remains provisional.
Spring deformation and irregular terrain have not been validated.
Visual acceptance of the canopy remains open.

**Documentation:** alternative text, captions and commands reviewed. Testing with a beginner and an audit of the published page: not performed.
