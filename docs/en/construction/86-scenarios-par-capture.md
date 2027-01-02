# 86 — Check the other per-capture scenarios

[Français](../../construction/86-scenarios-par-capture.md) · [Contents](README.md)

**Goal:** check legacy tools in FlightGear with the check active before each image.
**Audience:** people who check capture tools. **Prerequisites:** FlightGear, its data, the SW233 package and Python with project dependencies.

## Understand the scope

Workshop 85 checked `airspeed_bench` and `root_junction_bench` with this check.
This batch replays the other 22 tools, including `airframe_bench` and `capture_preview`.
The pressure and variometer oblique variants bring the total to 24 scenarios.
The plan was committed before testing: `92b01fd`.

Each scenario creates a separate FlightGear session. The launcher passes capture context only to its child tool.
This context contains the process, local port and session identifier.
Before each image, the tool checks the window and session identity. It then validates the received content.
Raw diagnostics remain separate. No tool automatically restores a window after rejection.

## Replay a scenario

1. Choose a new output folder.
2. Adapt the command paths to your installation.
3. Run the command from the repository.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package "D:/SW233-work/vis116/package" `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output "D:/SW233-work/vis125/replay" `
  --only altimeter_bench
```

4. Read `report.json` in the tool folder.
5. Check `passed`, `capture_context` and `session_closed`.
6. If rejected, read `tool.log` and, when present, `window-rejections.jsonl`.

Success means that the scenario completed and its images passed automatic checks.
It does not certify part accuracy or flight behavior.
A failure remains in its folder. Each new attempt must use a different folder.

## Fixture conditions

The fixture explicitly prepares a visible window before the initial check. It records the previous state in `fixture_events`.
This preparation belongs to testing; the production launcher does not restore the window.
Static scenes use disabled flight calculations. Recordings use JSBSim in flight; some other tests use it on the ground.
Shutdown targets only the processes created by the launcher.

## Checks that remain open

Full video review, physical validation and beginner testing remain separate from this batch.
Other computers and platforms, minimization causes and tools started without context remain to be checked.
The model and its version **0.1.0-alpha.33** do not change.

## Observed results

All 24 scenarios passed on their first attempt. All 24 sessions are closed; no `fgfs` process remained after testing.
All 1,322 images pass automatic validation and SHA-256 hash verification.
A hash helps verify that a published file matches the tested file.
No window rejection or retry was recorded. Initial window preparation remains documented; this result does not resolve spontaneous minimization.

| Scenario | Accepted images | Report | Reviewed image |
|---|---:|---|---|
| `airframe_bench` | 10 | [Report airframe_bench](../../images/lot125/airframe_bench/report.json) | [Image airframe_bench](../../images/lot125/airframe_bench/captures/crew-far.png) |
| `altimeter_bench` | 8 | [Report altimeter_bench](../../images/lot125/altimeter_bench/report.json) | [Image altimeter_bench](../../images/lot125/altimeter_bench/captures/alt-0.jpg) |
| `balance_native` | 3 | [Report balance_native](../../images/lot125/balance_native/report.json) | [Image balance_native](../../images/lot125/balance_native/captures/chargement-140-220.jpg) |
| `canopy_bench` | 30 | [Report canopy_bench](../../images/lot125/canopy_bench/report.json) | [Image canopy_bench](../../images/lot125/canopy_bench/captures/cockpit-equipage-0-000.jpg) |
| `capture_preview` | 1 | [Report capture_preview](../../images/lot125/capture_preview/report.json) | [Image capture_preview](../../images/lot125/capture_preview/captures/exterior.jpg) |
| `checklist_bench` | 10 | [Report checklist_bench](../../images/lot125/checklist_bench/report.json) | [Image checklist_bench](../../images/lot125/checklist_bench/captures/bascule-ouverte-en.jpg) |
| `compass_bench` | 24 | [Report compass_bench](../../images/lot125/compass_bench/report.json) | [Image compass_bench](../../images/lot125/compass_bench/captures/biais-000.jpg) |
| `elevator_bench` | 3 | [Report elevator_bench](../../images/lot125/elevator_bench/report.json) | [Image elevator_bench](../../images/lot125/elevator_bench/captures/bas.jpg) |
| `enclosure_bench` | 5 | [Report enclosure_bench](../../images/lot125/enclosure_bench/report.json) | [Image enclosure_bench](../../images/lot125/enclosure_bench/captures/cockpit.jpg) |
| `finishing_bench` | 6 | [Report finishing_bench](../../images/lot125/finishing_bench/report.json) | [Image finishing_bench](../../images/lot125/finishing_bench/captures/cockpit.png) |
| `installation_bench` | 2 | [Report installation_bench](../../images/lot125/installation_bench/report.json) | [Image installation_bench](../../images/lot125/installation_bench/captures/cockpit.jpg) |
| `occupants_bench` | 8 | [Report occupants_bench](../../images/lot125/occupants_bench/report.json) | [Image occupants_bench](../../images/lot125/occupants_bench/captures/arriere-moins.jpg) |
| `panel_bench` | 2 | [Report panel_bench](../../images/lot125/panel_bench/report.json) | [Image panel_bench](../../images/lot125/panel_bench/captures/heading-010.jpg) |
| `placard_bench` | 6 | [Report placard_bench](../../images/lot125/placard_bench/report.json) | [Image placard_bench](../../images/lot125/placard_bench/captures/en-biais.jpg) |
| `pressure_window_bench` | 8 | [Report pressure_window_bench](../../images/lot125/pressure_window_bench/report.json) | [Image pressure_window_bench](../../images/lot125/pressure_window_bench/captures/pression-28.00.jpg) |
| `radio_bench` | 4 | [Report radio_bench](../../images/lot125/radio_bench/report.json) | [Image radio_bench](../../images/lot125/radio_bench/captures/biais-10.jpg) |
| `radio_tuning_bench` | 13 | [Report radio_tuning_bench](../../images/lot125/radio_tuning_bench/report.json) | [Image radio_tuning_bench](../../images/lot125/radio_tuning_bench/captures/borrow.jpg) |
| `record_compass` | 495 | [Report record_compass](../../images/lot125/record_compass/report.json) | [Image record_compass](../../images/lot125/record_compass/captures/0000.jpg) |
| `record_variometer` | 432 | [Report record_variometer](../../images/lot125/record_variometer/report.json) | [Image record_variometer](../../images/lot125/record_variometer/captures/0000.jpg) |
| `variometer_bench` | 7 | [Report variometer_bench](../../images/lot125/variometer_bench/report.json) | [Image variometer_bench](../../images/lot125/variometer_bench/captures/vario--1000.jpg) |
| `visual_demo` | 224 | [Report visual_demo](../../images/lot125/visual_demo/report.json) | [Image visual_demo](../../images/lot125/visual_demo/captures/0000.jpg) |
| `visuals_bench` | 6 | [Report visuals_bench](../../images/lot125/visuals_bench/report.json) | [Image visuals_bench](../../images/lot125/visuals_bench/captures/both.jpg) |
| `pressure_window_bench-oblique` | 8 | [Report pressure_window_bench-oblique](../../images/lot125/pressure_window_bench-oblique/report.json) | [Image pressure_window_bench-oblique](../../images/lot125/pressure_window_bench-oblique/captures/pression-28.00.jpg) |
| `variometer_bench-oblique` | 7 | [Report variometer_bench-oblique](../../images/lot125/variometer_bench-oblique/report.json) | [Image variometer_bench-oblique](../../images/lot125/variometer_bench-oblique/captures/vario--1000.jpg) |

All 24 table images were visually reviewed and published without retouching. This selection does not replace full sequence review.

![Exterior view of the glider with wings and fuselage visible above the terrain.](../../images/lot125/capture_preview/captures/exterior.jpg)

Figure 1 — Exterior preview obtained with active context and per-capture checks.

![Oblique altimeter view with pressure set to 28.00 inHg.](../../images/lot125/pressure_window_bench-oblique/captures/pression-28.00.jpg)

Figure 2 — Oblique pressure-window variant. The displayed number is a test input.

See the [session summary](../../images/lot125/summary.json), [method](../../images/lot125/method.json) and [selection hashes](../../images/lot125/selection.json).
The [executed fixture](../../images/lot125/native_fixture.txt) contains this computer’s paths. Adapt these paths and choose a new output before replaying it.
This fixture also calls the two tools absent from the public command choices: `airframe_bench` and `capture_preview`.
Complete images and logs remain in `D:/SW233-work/vis125/native`.

This batch adds only evidence and documentation. The previous code’s 218-test suite was not rerun locally.
Source checks and all 70 FR/EN pair checks were run for this documentation.
