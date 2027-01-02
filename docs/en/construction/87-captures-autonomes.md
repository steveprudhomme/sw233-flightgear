# 87 — Protect a capture without the launcher

[Français](../../construction/87-captures-autonomes.md) · [Contents](README.md)

## Goal

Audience: people who use capture tools with Python and FlightGear.
A session is one FlightGear instance. Its PID is its process number.
The port is the number used to reach its local service.

The 30 standalone commands now require explicit session binding.
A command without binding stops before it changes simulator settings.
Older capture commands need the two options shown below.

## Prepare the session

1. Start a dedicated session with the selected HTTP port.
2. Add `--prop:/sim/sw233/test-session-id=vis126-standalone` to its launch options.
3. Replace this identifier with a unique value for each new session.
4. Find this instance's PID in Windows Task Manager.
5. Keep exactly one FlightGear window visible and not minimized for this process.

Wait until loading is complete. Binding does not change an existing session identifier.
Tools then change their test settings: use a session without a personal flight in progress.

## Run a capture

From the repository root, replace the PID and port with your session values.
The `work` folder must exist to receive the rejection log.
The log retains rejection reasons; it does not contain accepted captures.

```powershell
New-Item -ItemType Directory -Force work
$fgPid = 12345
python tools/airspeed_bench.py work/captures-autonomes --port 18347 --capture-pid $fgPid --capture-session-id vis126-standalone --capture-rejections work/refus-autonomes.jsonl
```

Expected result: four JPEG images in `work/captures-autonomes` and a zero exit code.
The tool leaves FlightGear open. Close the dedicated session when you finish testing.

The `tools.legacy_native_suite` launcher already supplies binding in its child command's environment.
Do not add binding options to that child command: overriding an inherited context is rejected.
Launchers that create their own process keep their PID check.

## Understand a rejection

| Symptom | Action |
|---|---|
| Missing options | Supply `--capture-pid` and `--capture-session-id`. |
| Foreign session | Check the dedicated session's port and identifier. |
| Missing or minimized window | Check the PID and restore the window yourself before a new test. |
| Stop after some images | Retain the incomplete folder and log; use a new folder for the next test. |

Binding is checked before settings change, then before each image request.
The tool does not restore the window or automatically retry a rejected capture.
Ordinary read requests and raw diagnostics keep their existing behavior.

## VIS-81.15 results

Plan committed before code: `04fd901`. Local tests used Windows, FlightGear 2024.1 and the unchanged alpha.33 model.

| Test | Result | Retained images |
|---|---|---:|
| Missing options | Rejected before settings change | 0 |
| Foreign identifier | Rejected before settings change | 0 |
| Missing PID | Rejected before settings change | 0 |
| Standalone JPEG command | Passed | 4 |
| First PNG test | Stopped on a minimized window; minimization cause not established | 7 |
| New PNG test, separate folder | Passed | 20 |
| Deliberate minimization after the first image | Next capture rejected | 1 |
| Command with launcher context | Passed | 4 |

All three fixture-created sessions are closed. Each standalone command left its session open for the fixture.
All 36 images passed content checks and received a SHA-256 hash.
Two images were visually reviewed; they remain dark and do not support a detailed model review.
The fixture explicitly restores its window before each test session. Production code never restores it.
All 224 automated tests pass, along with help for 30 commands and 12 targeted tests after the final extension.

![Airspeed instrument visible in a dark JPEG capture.](../../images/lot126/ias-40.jpg)

JPEG received by the standalone command. The filename does not prove that the displayed speed is accurate.

![Dark oblique view showing the canopy and wing junction.](../../images/lot126/root-junction.png)

PNG received during the new test. This image confirms a non-uniform scene, without validating its geometry.

Evidence: [first attempt](../../images/lot126/native/report.json), [new test](../../images/lot126/native-followup/report.json),
[inherited context](../../images/lot126/native-followup/inherited/airspeed_bench/report.json), [images and hashes](../../images/lot126/images.json),
[command help](../../images/lot126/cli.json), [first fixture](../../images/lot126/native.py.txt) and [next fixture](../../images/lot126/followup.py.txt).
Archived fixture scripts contain test-computer paths; they are not portable commands.

## Outstanding checks

Native window checks cover Windows. This check remains unavailable on other platforms.
The window can change after its check, so the received image content is checked separately.
The PID and identifier are test safeguards, not security authentication.
The 30-command matrix is now checked in [workshop 88](88-matrice-autonome.md).
Other computers and beginner testing remain outstanding.
This test does not validate dimensions, flight behavior or overall compliance with standards.

