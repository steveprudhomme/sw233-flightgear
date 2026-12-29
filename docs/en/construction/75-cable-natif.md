# 75 — Check the winch cable on the ground

[Français](../../construction/75-cable-natif.md) · [Release control](74-largage-fonctionnel.md)

**Audience:** contributors who can run a Python command.
**Goal:** check that both controls release a cable whose force FlightGear calculates.
The winch pulls the cable. The hitch holds this cable until release.

## Prepare the test

Use the SW233 **0.1.0-alpha.32** package, Python with the project dependencies, and FlightGear.
The recorded test uses **FlightGear 2024.1.7**, JSBSim and previously installed CYJN scenery.
FlightGear data must include the native `towing` module with JSBSim support.
The test does not download scenery from the Internet.

1. Open a terminal at the repository root.
2. Replace the five paths in the command with the corresponding local paths.
3. Choose an output folder that does not exist yet.
4. Run the command.

```powershell
python -m tools.cable_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-cable-check"
```

`--fgfs` identifies the FlightGear program. `--fg-root` identifies its data.
`--aircraft` contains the package's SW233 folder. `--scenery` contains the CYJN scenery.
`--output` receives four images, `report.json` and `flightgear.log`.
Local port 18334 must be free. Use `--port` to select a different port.

**Expected result:** the command displays “Câble vérifié, séance fermée / Cable checked, session closed”.
The report contains `passed: true` and `session_closed: true`.
A failed check returns a failure code. The program closes only the session it started.

## Understand the check

The program attaches the native cable, briefly starts the winch, and waits for tension above 10 pounds-force.
It then calls the rear control and repeats the test with the front control.
It does not write to force inputs to produce this tension.
Properties are read in sequence; they are not a perfectly simultaneous measurement.

| Control | Measured tension before release (lb) | After release (lb) | One second later (lb) |
|---|---:|---:|---:|
| Rear | 44.324237 | 0 | 0 |
| Front | 44.747607 | 0 | 0 |

Ground contact remains true in the samples. Speed remains below 0.001 knot.
The status changes from “Au moins un crochet fermé” to “Crochets ouverts”.
These French messages mean “At least one hitch closed” and “Hitches open”.
The [full report](../../images/lot114/report.json) stores the values and image digests.

![Glider on the ground; a white cable is visible ahead of the nose before rear release.](../../images/lot114/rear-attached.jpg)

Figure 1 — Rear control: cable attached, before tension starts.

![Same view after rear release; the cable no longer reaches the glider.](../../images/lot114/rear-released.jpg)

Figure 2 — Rear control: visible separation after release.

![White cable visible again ahead of the nose before the front control test.](../../images/lot114/front-attached.jpg)

Figure 3 — Front control: new attachment, with the same camera framing.

![Same view after front release; the cable has left the nose.](../../images/lot114/front-released.jpg)

Figure 4 — Front control: visible separation after release.

## Troubleshoot and respect the limits

**The cable still exists after release.** This is normal while it rewinds toward the winch.
The `rope/exist` property remains true, but the hitch is open and tension is zero.
Earlier messages at the top of the image remain briefly. They do not show the current hitch state.

**The program refuses to start.** Check the output folder, free port and paths.
**There is no tension.** Read `flightgear.log` and check for the compatible native module.

Assembly D44 in the maintenance manual confirms both controls for the main hitch.
The D44–D48 reference provides no new dimension here that would justify a model change.
Handle travel and the force application point remain estimates.
The visible gap near the nose still needs a dimensional check; these images do not validate exact alignment.

This automatic test calls the shared controller. It does not validate a physical **o** key press.
It validates neither an aerotow flight nor a complete winch launch or their performance.
No functional defect was reproduced within this scope. The model and its alpha.32 version remain unchanged.
This guide extends the Markdown pages; previously published PDFs do not include this workshop.

Next: [check the attachment below the nose](76-alignement-cable.md).
