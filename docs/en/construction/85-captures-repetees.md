# 85 — Check every legacy capture

[Français](../../construction/85-captures-repetees.md)

**Goal:** stop a tool if its FlightGear window becomes unusable during capture.
**Audience:** people who check the model. **Before you start:** install FlightGear, the SW233 package and Python with the project dependencies.

## Understand the change

VIS-81.12 checked the window before starting legacy tools. Minimization after that check could still reach their image request.
VIS-81.13 checks each JPEG or PNG request in the 24 listed tools when they receive the launcher context.
A context contains the process number, local port and unique session identifier.
The process number, called PID, identifies the FlightGear program created for this test.

Before each image, the check follows this order:

1. Check that the address targets the expected local port.
2. Check that the process window is visible, not minimized and large enough.
3. Read the session identifier from FlightGear.
4. Request the image if that identifier matches the context.

The check does not restore the window. It does not retry a rejected capture.
Image content validation remains active after reception.
Property requests continue to work so that tools can restore their settings.

## Run a test

1. Adapt the command paths to your installation.
2. Choose a new output folder.
3. Run the following command from the repository.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package "D:/SW233-work/vis116/package" `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output "D:/SW233-work/vis124/replay" `
  --only airspeed_bench root_junction_bench
```

4. Read `report.json` in each tool folder.
5. Check `passed` and `session_closed`.
6. If rejected, read `window-rejections.jsonl` and `tool.log`.

A `passed: false` result is not visual validation. The launcher closes its tool and simulator even after rejection.
It retains images already written. Its `images` array can remain empty if the child fails before the final summary.

## Check minimization during testing

1. Start only `airspeed_bench` in a new folder.
2. Wait for the first image in `captures`.
3. Minimize the FlightGear window for this test.
4. Check the log for rejection of the next capture.
5. Check session closure in `report.json`.

The tool runs quickly. This batch uses a fixture that watches for the first image, then minimizes the created process window.
The fixture explicitly restores the window initially to establish a test condition. Production code never does this.

## Scope and limitations

The launcher passes `SW233_CAPTURE_CONTEXT` only to its child. It does not change the global environment.
A tool started alone without this context keeps its previous behavior: image validation, but no inherited Windows check.
The raw diagnostic from workshop 83 remains separate to reproduce failures.
On other platforms, Windows checking is unavailable; image validation and session identification remain in use.
The window can change after the check. Image validation remains necessary for this short interval.

Spontaneous minimization causes, other computers and other platforms remain to be checked.
This batch does not validate model dimensions, flight behavior or all legacy-tool videos.
The aircraft version remains **0.1.0-alpha.33**. The plan was committed before code: `6a0f3fe`.

## Observed results

Three FlightGear sessions were created and closed. The normal JPEG scenario produces four images; the PNG scenario produces twenty.
The minimization scenario retains its first image, then fails with the reason “Minimized window”. No second image is written.
All 25 written images pass automatic validation. The two images below were visually reviewed.

![Retained first JPEG capture: airspeed indicator before minimization.](../../images/lot124/jpeg-midtest-minimized/airspeed_bench/captures/ias-40.jpg)

Figure 1 — Valid image retained before rejection. This instrument view is not a flight test.

![PNG capture of the left junction with grille and canopy frame.](../../images/lot124/png-normal/root_junction_bench/captures/racine-gauche-equipage-0-ouvert-0.png)

Figure 2 — PNG capture obtained with active checks.

See the [three-session summary](../../images/lot124/summary.json), [recorded rejection](../../images/lot124/jpeg-midtest-minimized/airspeed_bench/window-rejections.jsonl) and [image hashes](../../images/lot124/selection.json).
The [native fixture used](../../images/lot124/native_fixture.txt) retains this machine’s paths; adapt those paths before replaying it.
Complete captures remain in `D:/SW233-work/vis124/native`. Only two images are published.

The first test run reported four Git errors. An environment mock removed an empty value on Windows.
The test now uses a mock dictionary without changing the system environment. The launcher test also checks context passed to its child.

All 218 automated tests pass. Translation tracking covers 69 FR/EN pairs.
