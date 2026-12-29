# 76 — Check the cable attachment below the nose

[Français](../../construction/76-alignement-cable.md) · [Release test](75-cable-natif.md)

**Audience:** people who check the model and its dimensions.
**Result:** alignment is not validated. The cable starts in empty space below the nose.
The check is complete; the hitch correction remains open.
The plan was committed before work started: `bc90dd7`.

## Compare with the manual

The supplied maintenance manual shows assembly **33100-5** on page **D44**, PDF page **127**.
Pages **D45–D48**, PDF pages **128–131**, give its parts list.
The parts list identifies the components by their drawing numbers.

| Item | Reference | Supported conclusion |
|---|---|---|
| 44 | 1B221-3, large hook; 10232A-1, small hook | Two main hitch variants, depending on serial number |
| 45 | 1B217-1 or 1B217-5 | Corresponding release arm |
| 63 | 1B221-1A or 10232A-1 | Optional CG hitch, separate from the main assembly |

These pages show a hook attached to the structure. They do not dimension its contact point with the cable ring.
The [A11/A12 balance stations](../../references/manuel-stations-369.md) do not give this position either.
The large balance drawing therefore cannot replace a hitch dimension.
The internal linkage cable's 3/32-inch diameter does not specify the external tow cable diameter.
The handling tube at the nose tip remains a separate part.

## Measure the current model

The model frame uses metres: **x aft, y right, z up**.
The visual reference point, named `VRP` in JSBSim, is zero.

| Measurement | Value |
|---|---:|
| Force point, x / y / z | 0.270 / 0 / −0.420 m |
| Shell underside at the same x and y | z = −0.208959 m |
| Vertical gap between point and shell | **211.0 mm** |

These values describe the model files. They are not dimensions measured on the real glider.
The vertical gap is not the shortest distance to the shell.
The survey intersects the fuselage triangles with a vertical line through the force point.

![Model nose projection. The red force point lies 211 millimetres below the shell at the same longitudinal position.](../../images/lot115/section-en.png)

Figure 1 — Model survey, with the separate handling tube. [Values and source digests](../../images/lot115/survey.json).

The geometry inventory contains the fuselage and `poignee-nez`, but no external tow hook.
The estimated point therefore cannot be compared with an existing visible hook.

## Check in FlightGear

The test uses **FlightGear 2024.1.7**, JSBSim, CYJN and the **alpha.32** package.
The native cable uses axes x forward, y left and z up.
FlightGear correctly converts the winch point to **−0.270 / 0 / −0.420 m**.
The defect therefore does not come from a reversed sign in this conversion.
The aerotow hitch was not attached during this test and retains its initial visual coordinates; its native attachment needs a separate check.

![FlightGear close view: the white cable ends in empty space below the nose; the handling tube is higher.](../../images/lot115/rear-attached.jpg)

Figure 2 — Before release. The close view confirms the visible gap; it does not measure a real aircraft dimension.

![Same close view after release: the cable is no longer near the nose.](../../images/lot115/rear-released.jpg)

Figure 3 — After rear release. The model is unchanged between the images.

The rear and front controls remove calculated tension of **57.88 lb** and **59.77 lb**, respectively.
Force remains zero after one second. Ground contact remains true in the samples.
The session is closed. The [native report](../../images/lot115/report.json) stores coordinates and the four captures.
Earlier messages on screen do not necessarily describe the current hitch state.

## Reproduce the measurements

Requirements: Python and the [project dependencies](../../../requirements-dev.txt), then FlightGear with installed data and scenery.

1. Open a terminal at the repository root.
2. Run the survey in a new folder.

```powershell
python -m tools.hitch_survey "PATH/new-survey"
```

The folder contains `survey.json`, `section-fr.png` and `section-en.png`.

3. Replace the paths in the following command with local paths.
4. Run the test in another new folder.

```powershell
python -m tools.cable_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-nose-check" --nose-view
```

The [test options](75-cable-natif.md) are unchanged. `--nose-view` adds the close view and native coordinates.
The report must show `passed: true` and `session_closed: true` for release operation.
This result does not mean that geometric alignment is correct.

## Correction still needed

Build the main hitch and its support before setting the cable contact point.
Confirm the variant using the serial number, then obtain a dimension or explicitly define a visual estimate.
Make the visible attachment and force point coincide; then repeat this test.
Moving only the cable to the shell would hide the missing hitch.
EXT-47e and the VIS-81.4 correction remain open. No aircraft file changed; the version remains alpha.32.
Manual images remain local. Published illustrations here come from the model and FlightGear.
