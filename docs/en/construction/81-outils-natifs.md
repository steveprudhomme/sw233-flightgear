# 81 — Check the other 22 tools in FlightGear

[Français](../../construction/81-outils-natifs.md) · [Contents](README.md) · [Image validation](80-captures-anciennes.md)

**Audience:** people who check the model and capture tools.
**Goal:** replay legacy scenarios in FlightGear, then separate successful checks from open checks.
**Requirements:** FlightGear, its data and scenery, the SW233 package and the project Python environment.
Install the project dependencies, including Pillow and JSBSim, in that environment.

The VIS-81.9 plan was committed as `165a172` before changes.
The model remains version 0.1.0-alpha.33. This stage changes no part or dimension.

## Understand the scope

The previous workshop ran `airframe_bench` and `capture_preview` in FlightGear.
This stage covers the other 22 tools in the [inventory](../../images/lot119/inventory.json).
Oblique pressure and variometer variants bring the total to 24 scenarios.
The altimeter includes pressure settings. The compass includes transitions across the ends of its scale.

The [runner](../../../tools/legacy_native_suite.py) starts a new session for each scenario.
It checks the session identifier before changing simulator properties.
It keeps the log and report, even if the tool fails.
It closes only its own processes, including after a timeout.
It rejects an existing folder. A new attempt must use a different folder.

Static instruments and views use `--fdm=null`, which disables flight calculations.
Initial values drive the display. They are not physical measurements.
Mass and control tests use JSBSim on the ground.
The two recordings use JSBSim in flight, with an active clock.

| Group | Tools |
|---|---|
| Instruments and labels | `airspeed_bench`, `altimeter_bench`, `compass_bench`, `panel_bench`, `placard_bench`, `pressure_window_bench`, `radio_bench`, `radio_tuning_bench`, `variometer_bench` |
| Geometry and presentation | `canopy_bench`, `enclosure_bench`, `finishing_bench`, `root_junction_bench`, `visual_demo`, `visuals_bench` |
| Mass, controls and interface | `balance_native`, `checklist_bench`, `elevator_bench`, `installation_bench`, `occupants_bench` |
| Flight sequences | `record_compass`, `record_variometer` |

## Repeat the check

From the repository root:

1. Activate the project Python environment.
2. Adapt the paths below to your installation.
3. Choose an output folder that does not exist.
4. Run the suite.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package D:/SW233-work/vis116/package `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output D:/SW233-work/vis120/replay
```

5. Open `summary.json` in the output folder.
6. Check `passed` and `session_closed` for each scenario.
7. Read `tool.log` and `report.json` for each failure.
8. Open the images in the `captures` subfolder.
9. Compare the views and values with the requested scenario.

The suite continues after a tool fails. It returns a failure code if at least one scenario fails.
Loading waits up to 90 seconds. Each tool then has 600 seconds.
The default local port is `18337`. Use `--port` to select another port.
The `--only balance_native elevator_bench` option limits the suite to the listed tools.
It does not reduce their scenarios. Oblique variants remain included for the applicable tools.

## Interpret the evidence

Automatic validation checks the format, decoding, dimensions and uniformity of each saved image.
It keeps a SHA-256 fingerprint to identify the exact file data.
This fingerprint identifies a file; it does not prove that the view is correct.
Visual review covers the sample listed in the results, not every frame in the sequences.

Logs and measurements are kept with the results.
Published logs normalize line endings and remove trailing spaces. Original logs remain in the local folders.
Published images are a selection of original captures. Full sequences remain in the local test folder.
Settings are reported as restored only when the tool report checks them.
Closing all sessions remains a separate check.

## Results from 1 January 2027

FlightGear 2024.1.7, Windows, 1280 × 720 pixel images, model 0.1.0-alpha.33.
The automated suite passes **196 tests**. Three new tests check the inventory, isolation and closure after timeout.
Style, source and translation checks also run before publication.

The 22 tools cover 24 scenarios. Repeated attempts bring the total to 32 sessions, all closed.
7 attempts stopped after a 1 × 1 pixel response. Their reports and logs remain available.
The retained successful runs contain 1793 automatically checked images.
Reports do not count partial images from an interrupted run as a successful scenario.

The [complete matrix](../../images/lot120/matrix.json) links each scenario to its report.
The table shows the latest successful attempt, when available.

| Tool or variant | Technical result | Retained attempt | Images |
|---|---|---|---|
| `airspeed_bench` | Passed | [attempt1](../../images/lot120/attempt1/airspeed_bench/report.json) | 4 |
| `altimeter_bench` | Passed | [attempt1](../../images/lot120/attempt1/altimeter_bench/report.json) | 8 |
| `balance_native` | Passed | [attempt2](../../images/lot120/attempt2/balance_native/report.json) | 3 |
| `canopy_bench` | Passed | [attempt1](../../images/lot120/attempt1/canopy_bench/report.json) | 30 |
| `checklist_bench` | Passed | [attempt3](../../images/lot120/attempt3/checklist_bench/report.json) | 10 |
| `compass_bench` | Passed | [attempt1](../../images/lot120/attempt1/compass_bench/report.json) | 24 |
| `elevator_bench` | Passed | [attempt2](../../images/lot120/attempt2/elevator_bench/report.json) | 3 |
| `enclosure_bench` | Passed | [attempt1](../../images/lot120/attempt1/enclosure_bench/report.json) | 5 |
| `finishing_bench` | Passed | [attempt1](../../images/lot120/attempt1/finishing_bench/report.json) | 6 |
| `installation_bench` | Passed | [attempt1](../../images/lot120/attempt1/installation_bench/report.json) | 2 |
| `occupants_bench` | Passed | [attempt1](../../images/lot120/attempt1/occupants_bench/report.json) | 8 |
| `panel_bench` | Passed | [attempt1](../../images/lot120/attempt1/panel_bench/report.json) | 2 |
| `placard_bench` | Passed | [attempt1](../../images/lot120/attempt1/placard_bench/report.json) | 6 |
| `pressure_window_bench` | Passed | [attempt1](../../images/lot120/attempt1/pressure_window_bench/report.json) | 8 |
| `pressure_window_bench-oblique` | Passed | [attempt1](../../images/lot120/attempt1/pressure_window_bench-oblique/report.json) | 8 |
| `radio_bench` | Passed | [attempt1](../../images/lot120/attempt1/radio_bench/report.json) | 4 |
| `radio_tuning_bench` | Passed | [attempt1](../../images/lot120/attempt1/radio_tuning_bench/report.json) | 13 |
| `record_compass` | Passed | [attempt1](../../images/lot120/attempt1/record_compass/report.json) | 785 |
| `record_variometer` | Passed | [attempt2](../../images/lot120/attempt2/record_variometer/report.json) | 600 |
| `root_junction_bench` | Passed | [attempt1](../../images/lot120/attempt1/root_junction_bench/report.json) | 20 |
| `variometer_bench` | Passed | [attempt2](../../images/lot120/attempt2/variometer_bench/report.json) | 7 |
| `variometer_bench-oblique` | Passed | [attempt2](../../images/lot120/attempt2/variometer_bench-oblique/report.json) | 7 |
| `visual_demo` | Passed | [attempt2](../../images/lot120/attempt2/visual_demo/report.json) | 224 |
| `visuals_bench` | Passed | [attempt1](../../images/lot120/attempt1/visuals_bench/report.json) | 6 |

The [reviewed selection](../../images/lot120/selection.json) contains 83 original images, published without editing.
For static tools, the sample contains the first, middle and last image sorted by filename.
All six crew and livery views from `visuals_bench` are reviewed.
Each flight recording phase and demonstration scene contributes its middle frame.
This sample can identify wrong framing. It does not replace a frame-by-frame review of all sequences.
Complete data remain in `D:/SW233-work/vis120/attempt*` on the test computer.
Published reports also list fingerprints for images kept only in those local folders.

![Left root: grey panel, round opening and canopy frame are visible.](../../images/lot120/attempt1/root_junction_bench/captures/racine-gauche-equipage-1-ouvert-1.png)

Left root: grey panel, round opening and canopy frame are visible.

![Raised elevator in the rear view of the model.](../../images/lot120/attempt2/elevator_bench/captures/haut.jpg)

Raised elevator in the rear view of the model.

![Compass at the end of the sequence: indication close to the magnetic heading of 330 degrees.](../../images/lot120/attempt1/record_compass/captures/0784.jpg)

Compass at the end of the sequence: indication close to the magnetic heading of 330 degrees.

![Variometer at the end of the descent, spoilers extended.](../../images/lot120/attempt2/record_variometer/captures/0599.jpg)

Variometer at the end of the descent, spoilers extended.

## Visual defect still open

The “Poste arrière — tenue et harnais” scene in `visual_demo` mainly shows the wing, frame and sky.
The expected seat and harness are not visible in the middle frame, `0176.jpg`.
The lateral scene, `0144.jpg`, also does not clearly confirm spoiler position.
The script completes and restores its settings, but these views still need correction and another test.
Technical success for all 24 scenarios therefore does not mean complete visual validation of all 22 tools.

![Expected rear-seat view: the image shows the wing, frame and sky; the seat is outside the frame.](../../images/lot120/attempt2/visual_demo/captures/0176.jpg)

This image is kept as evidence of incorrect framing. It is not presented as a validated rear-seat view.

## Read measurements within their scope

Read the [compass flight measurements](../../images/lot120/attempt1/record_compass/captures/vol.csv) and [variometer flight measurements](../../images/lot120/attempt2/record_variometer/captures/vol.csv).

The three loads give 970, 790 and 970 lb. Their centre of gravity matches calculations for the installed model.
These values do not validate the real glider’s loading envelope.
The elevator reaches approximately −23°, 0° and +23°, following the test commands.
This check compares the command with the model; it does not certify the manual’s angles.

The compass ends its sequence in phase 5. The final difference between magnetic and indicated headings is less than 0.1°.
The images also show compass lag during turns.
Radio tests check the display and frequency steps, without testing audio or a network link.

Pressure, radio and finishing reports confirm that their settings were restored.
Other tools do not all have a complete check after restoring settings.
The runner closes their dedicated sessions; closure is not proof that settings were restored.

## Troubleshoot

| Symptom | Action |
|---|---|
| Rejected 1 × 1 pixel capture | Keep the folder and log. Repeat the test in a new folder. |
| Port in use | Select another port with `--port`. |
| Missing Python module | Activate the project environment and install its dependencies. |
| Timeout | Read the logs and keep partial measurements. |
| Readable image with wrong framing | Keep visual validation open and correct the view in a separate stage. |

The cause of intermittent 1 × 1 pixel responses remains unknown.
This stage does not certify dimensions, the actual variant, the physical keyboard, a full winch launch or tow flight.
Beginner testing and the accessibility audit remain open.
