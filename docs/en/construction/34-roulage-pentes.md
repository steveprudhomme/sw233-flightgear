# 34 · Observe the tyre while moving on a slope

[Français](../../construction/34-roulage-pentes.md) · English

**Audience:** beginners, with help for commands.
**Goal:** understand how the visible tyre follows the ground while the glider moves.

## Before starting

Read [workshop 33 (French)](../../construction/33-pneu-pentes.md).
You need FlightGear, Python and a working package from batch 55.
Use a separate test session. The launcher closes it when finished, including after an error.

## Understand

A **frame** is one step in the simulator display.
The flight calculation can restore ground contact between two drawing updates.
The tyre then briefly crossed the ramp surface.
The program now adjusts its position every frame.
Tyre shape, dimensions and flight forces are unchanged.

Ramps are surfaces created for testing.
Their angles are not manufacturer settings for the glider.
The manual confirms some landing-gear reference positions, but not simulated tyre deformation.

## See the result

1. Observe the gridded ramp and tyre in this capture.
2. Locate their meeting point beneath the wheel centre.

![The main wheel meets an inclined ramp beneath the glider fuselage.](../../images/lot55/pente-2.jpg)

*Figure 1 — FlightGear, batch 55: the scene is paused after longitudinal movement.*

3. Compare it with the horizontal surface.

![The tyre meets the horizontal gridded surface beneath the tilted fuselage.](../../images/lot55/pente-0.jpg)

*Figure 2 — FlightGear, batch 55: horizontal-ramp check after movement.*

An image shows one position. Successive measurements also check the times between photographed positions.
The record separates ground-contact samples from airborne samples.

## Repeat the trial with an adult

1. Build the seven ramps as described in workshop 33.
2. Build the working package from the repository.
3. Choose an empty results folder and a free port.
4. Adapt the paths in this command to your installation.

```powershell
python -m tools.rolling_session --executable "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" --aircraft "D:/SW233-work/rolling-55/candidate/Aircraft" --scenery "D:/SW233-work/slope-54/scenery" --terrain "C:/Users/steve/FlightGear/Downloads/TerraSync" --case 2 --output "D:/SW233-work/mon-essai-pente" --port 18200
```

A **port** is the number used to communicate with this FlightGear session.
The launcher rejects an occupied port to protect other sessions.
It also checks its session’s unique identifier before sending a command.
The [CODE-01B report](../../developpement/revision-code.md#lot-code-01b--code-01b-batch) describes shutdown tests.

5. Wait for the test to finish and its window to close.
6. Open `measure/fin.jpg` and `measure/results.json` in your chosen folder.

The test follows about three seconds of simulation, then pauses the clock before taking a capture.
It applies a small initial speed after half a second.
The slope may then accelerate, slow or reverse the glider.
This test is not a real piloting procedure.

## Check and correct

The folder must contain the capture, measurements and `flightgear.log`.
The sample count depends on the frame rate.
A negative difference means the tyre is too low relative to the measured plane.
A positive difference means it is too high.
Read the [batch 55 report](../validation/roulage-pentes-lot55.md) for results and scope.

If loading fails, check the paths and log.
If no contact measurements are available, do not report success.
If a trial leaves the ramp, shorten or redesign the path before drawing a conclusion.

## Find the references

Maintenance-manual PDF page 20 / A12 gives wheel stations for example aircraft 369.
Their difference is 196.25 inches, or 4.98475 m.
This dimension confirms neither the estimated tyre radius nor the prototype’s chosen spring stiffness.
See the [manual reading (French)](../../references/manuel-stations-369.md).

The program recipe remains in [workshop 32](../../construction/32-pneu-au-sol.md#recette-du-mouvement).
Added comments explain reference coordinates and update frequency in French and English.
[FlightGear signal documentation](https://wiki.flightgear.org/Using_listeners_and_signals_with_Nasal) describes the signal used to observe completed frames.

This text follows the project writing guide. A trial with a child and an audit of the published page remain pending.
