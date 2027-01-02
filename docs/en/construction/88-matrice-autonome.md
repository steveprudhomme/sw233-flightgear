# 88 — Check the 30 standalone commands

[Français](../../construction/88-matrice-autonome.md) · [Contents](README.md)

## Goal and audience

This guide is for people who test tools with Python and FlightGear.
It checks standalone launches with an explicit PID, port and session identifier.
The PID is the FlightGear process number. The identifier distinguishes sessions that use the same port at different times.
The plan was committed before testing: `4f81a16`.

## Test conditions

The package was rebuilt from the current repository into a new folder.
The fixture starts one FlightGear instance per command, on Windows, with a fixed daytime date.
It removes `SW233_CAPTURE_CONTEXT` from the child command's environment.
The command receives `--capture-pid`, `--capture-session-id` and `--capture-rejections`.
The fixture explicitly restores its window before the initial check. It does not restore it during the command.
Every rejection is retained. A new attempt must use another folder.
Cleanup targets only processes created for these tests.

Static scenes use `--fdm=null`. Flight tests and some ground tests use JSBSim.
The tyre check produces numeric values without an image.
The slope check uses the project's artificial ramps, with a stationary aircraft.
A successful command does not certify the model's physical accuracy.

## Replay a command

1. Prepare a dedicated session as described in [workshop 87](87-captures-autonomes.md).
2. Select a new output folder.
3. Copy the command from the tool's report.
4. Replace paths, port, PID and identifier with your session values.
5. Run the command from the repository root.
6. Check its exit code and output files.
7. Close your dedicated session when testing is complete.

Expected result: a zero exit code and the expected files for that tool.
After a rejection, retain partial files and read the log before a new test.
The [archived fixture](../../images/lot127/native.py.txt) records this computer's exact parameters.
It contains local paths to adapt; it is not a new public project command.

## Limits

Option variants are not an exhaustive matrix.
Other computers and platforms, minimization causes and attribution of earlier rejections remain open.
Full video review, beginner testing and physical validation remain separate.
The aircraft version remains **0.1.0-alpha.33**. No new aircraft release is created.


## Observed results

All 30 commands were executed. Twenty-eight passed on the first attempt with the current package.
Both new attempts passed, totaling 32 closed sessions with this package.
All 1366 images pass content and SHA-256 hash checks; six captures were visually reviewed.
The tyre passed its 24 numeric comparisons. All 66 package files match its manifest.

Two failures are retained: installation on a minimized window, then transparency with a missing property.
The new transparency test adds `--prop:bool:/sim/rendering/vsync-enable=false` when starting FlightGear.
This declared property does not prove the actual graphics driver setting.
Initial preparation used an older package. It was interrupted and its processes stopped before rebuilding.
Its results are excluded from the current total and archived separately.

| Command | First attempt | Images | Report |
|---|---|---:|---|
| `airframe_bench` | Passed | 10 | [airframe_bench](../../images/lot127/current/airframe_bench/report.json) |
| `airspeed_bench` | Passed | 4 | [airspeed_bench](../../images/lot127/current/airspeed_bench/report.json) |
| `altimeter_bench` | Passed | 8 | [altimeter_bench](../../images/lot127/current/altimeter_bench/report.json) |
| `balance_native` | Passed | 3 | [balance_native](../../images/lot127/current/balance_native/report.json) |
| `canopy_bench` | Passed | 30 | [canopy_bench](../../images/lot127/current/canopy_bench/report.json) |
| `capture_preview` | Passed | 1 | [capture_preview](../../images/lot127/current/capture_preview/report.json) |
| `checklist_bench` | Passed | 10 | [checklist_bench](../../images/lot127/current/checklist_bench/report.json) |
| `compass_bench` | Passed | 24 | [compass_bench](../../images/lot127/current/compass_bench/report.json) |
| `elevator_bench` | Passed | 3 | [elevator_bench](../../images/lot127/current/elevator_bench/report.json) |
| `enclosure_bench` | Passed | 5 | [enclosure_bench](../../images/lot127/current/enclosure_bench/report.json) |
| `finishing_bench` | Passed | 6 | [finishing_bench](../../images/lot127/current/finishing_bench/report.json) |
| `installation_bench` | Retained failure | 0 | [installation_bench](../../images/lot127/current/installation_bench/report.json) |
| `occupants_bench` | Passed | 8 | [occupants_bench](../../images/lot127/current/occupants_bench/report.json) |
| `panel_bench` | Passed | 2 | [panel_bench](../../images/lot127/current/panel_bench/report.json) |
| `placard_bench` | Passed | 6 | [placard_bench](../../images/lot127/current/placard_bench/report.json) |
| `pressure_window_bench` | Passed | 8 | [pressure_window_bench](../../images/lot127/current/pressure_window_bench/report.json) |
| `radio_bench` | Passed | 4 | [radio_bench](../../images/lot127/current/radio_bench/report.json) |
| `radio_tuning_bench` | Passed | 13 | [radio_tuning_bench](../../images/lot127/current/radio_tuning_bench/report.json) |
| `record_compass` | Passed | 495 | [record_compass](../../images/lot127/current/record_compass/report.json) |
| `record_variometer` | Passed | 431 | [record_variometer](../../images/lot127/current/record_variometer/report.json) |
| `root_junction_bench` | Passed | 20 | [root_junction_bench](../../images/lot127/current/root_junction_bench/report.json) |
| `variometer_bench` | Passed | 7 | [variometer_bench](../../images/lot127/current/variometer_bench/report.json) |
| `visual_demo` | Passed | 224 | [visual_demo](../../images/lot127/current/visual_demo/report.json) |
| `visuals_bench` | Passed | 6 | [visuals_bench](../../images/lot127/current/visuals_bench/report.json) |
| `glass_bench` | Retained failure | 0 | [glass_bench](../../images/lot127/current/glass_bench/report.json) |
| `reference_bench` | Passed | 9 | [reference_bench](../../images/lot127/current/reference_bench/report.json) |
| `tire_bench` | Passed | 0 | [tire_bench](../../images/lot127/current/tire_bench/report.json) |
| `wingtip_bench` | Passed | 2 | [wingtip_bench](../../images/lot127/current/wingtip_bench/report.json) |
| `rolling_bench` | Passed | 1 | [rolling_bench](../../images/lot127/current/rolling_bench/report.json) |
| `slope_bench` | Passed | 6 | [slope_bench](../../images/lot127/current/slope_bench/report.json) |

New attempts: [installation_bench](../../images/lot127/followup/installation_bench/report.json) (2 images), [glass_bench](../../images/lot127/followup/glass_bench/report.json) (18 images).

Additional evidence: [Images and hashes](../../images/lot127/images.json), [Visual sample](../../images/lot127/samples.json), [Package manifest](../../images/lot127/package-manifest.json), [Interrupted preparation](../../images/lot127/preliminary.json), [New-test fixture](../../images/lot127/followup.py.txt).

## Visual sample and framing limits

![Top view with a grid on the surfaces.](../../images/lot127/samples/airframe_bench.png)

Top view with a grid on the surfaces.

![Top view of the canopy and two occupants.](../../images/lot127/samples/canopy_bench.jpg)

Top view of the canopy and two occupants.

![Oblique view of the canopy and wing junction.](../../images/lot127/samples/root_junction_bench.png)

Oblique view of the canopy and wing junction.

![Wing-tip wheel partly cropped at the bottom of the image.](../../images/lot127/samples/wingtip_bench.jpg)

Wing-tip wheel partly cropped at the bottom of the image.

![Side view of the main tyre after rolling measurements.](../../images/lot127/samples/rolling_bench.jpg)

Side view of the main tyre after rolling measurements.

![Main tyre view near an artificial ramp.](../../images/lot127/samples/slope_bench.jpg)

Main tyre view near an artificial ramp.

Wing-tip wheel framing is corrected in [workshop 89](89-cadrage-roues-aile.md). Contact images remain insufficient for overall physical validation.
Shadows, perspective and artificial ramps limit their interpretation.
