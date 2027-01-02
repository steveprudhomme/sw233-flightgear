# Check the window before capture

[Français](../../construction/84-fenetre-capture.md) · [Workshop index](README.md)

**Audience:** people who use verification benches.
**Goal:** stop a test before capture if its window is minimized or unusable.
**Requirements:** Windows, FlightGear 2024.1.7, the SW233 alpha.33 package and Python with project dependencies.

## What changes

The [previous diagnosis](83-diagnostic-captures.md) reproduced 1 × 1 images when the FlightGear window was minimized.
The shared check now reads windows belonging to the process created by the launcher.
A process is a running instance of the program. Its identifier is called a PID.

The check requires one visible, non-minimized window of at least 320 × 180 pixels.
It rejects a missing, ambiguous, minimized or undersized window. It never restores or activates a window.
The message explains the rejection in French and English. The launcher closes its session and retains the findings.
A rejected capture is never silently retried.

| Tool | Added check |
|---|---|
| `legacy_native_suite` | Before starting each child tool |
| `cable_bench` and `aerotow_bench` | Before the scenario, then before each capture in their session |
| `rolling_session` | After loading completes, then before initial and final captures |
| `Session(port, capture_pid=...)` | Before each image request from this process-bound session |

The four launchers request a normal window without activation at startup.
This request does not guarantee its later state: checking remains necessary.
Rolling now waits for `initialized` and `sceneryloaded` before continuing.

A session without `capture_pid` retains received-image validation but does not receive this extra Windows check.
Legacy child tools have a launch preflight, not a window check before each of their direct requests.
Minimization after this check can therefore still trigger rejection by the image guard.
On other platforms, the report states `unsupported`; image validation remains active.

## Run a test

1. Open PowerShell at the repository root.
2. Select an output directory that does not yet exist.
3. Adjust these command paths for your installation.
4. Run the command.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 `
  --package D:/SW233-work/vis116/package `
  --scenery C:/Users/steve/FlightGear/Downloads/TerraSync `
  --output D:/SW233-work/vis123/replay `
  --only visual_demo
```

5. Keep the test window visible and not minimized during the test.
6. Wait for this session to close.
7. Open `visual_demo/report.json` in the output directory.
8. Check `window_preflight.status`, `passed` and `session_closed`.

`ready` means that the window was usable when checked.
`rejected` indicates rejection. The report retains the PID, dimensions and observed window states.
The child tool does not start if window preflight rejects the window.
`session_closed: true` confirms closure of the process created by this launcher.

## Understand a rejection

| Message | Next action |
|---|---|
| `Fenêtre réduite / Minimized window` | Retain the report; keep the window non-minimized during a separately identified new test |
| `Fenêtre absente ou ambiguë / Missing or ambiguous window` | Check that the process has one visible window before a new test |
| `Fenêtre trop petite / Window too small` | Use a window of at least 320 × 180 pixels for the next test |
| `unsupported` | Inspect image dimensions; the Windows check was not performed |

The launcher closes its session after rejection. The new test must use a different directory.
Do not replace the rejected report with a successful result.
The `capture_diagnosis` tool retains raw access: it must be able to reproduce failures.

## Completed checks

The VIS-81.12 plan was committed before implementation: `347a130`.
Eight FlightGear sessions were created and closed. The [test conditions](../../images/lot123/method.json) distinguish fixture interventions.

| Test | Observed result |
|---|---|
| Normal, minimized, restored cycle | 1, 0 and 1 HTTP requests respectively; rejection occurs before the image request |
| Launcher with deliberate minimization | Rejected before child-tool startup; no image |
| Launcher without intervention | Minimized window detected; rejection retained, no image |
| `visual_demo`, prepared window | Seven scenes, 224 valid images; settings restored |
| Ground cable, prepared window | Scenario completed, four valid images |
| Aerotow cable with artificial ground target | Scenario completed, six valid images; no qualified tow flight |
| Initial rolling test | Window rejection retained; no accepted physical result |
| Rolling after initialization wait | Scenario completed, two valid images and 180 samples |

In the four positive scenarios, the fixture explicitly restores the window before checking to establish the test condition.
This intervention is not part of production code. It does not turn earlier tests into successes.
Ambiguous, missing and undersized windows are tested automatically, without native reproduction of these three cases.

![Cockpit and instruments visible during the normal capture in the controlled cycle.](../../images/lot123/window-cycle/normal.jpg)

Normal window: one image request followed by a valid capture.

![Cockpit visible after restoration explicitly requested by the test fixture.](../../images/lot123/window-cycle/restored.jpg)

After fixture restoration: a new request succeeds. Between these images, rejection sent no image request.

See the [cycle report](../../images/lot123/window-cycle/report.json), [preflight rejection](../../images/lot123/launcher-minimized/visual_demo/report.json)
and [seven-scene report](../../images/lot123/launcher-restored/visual_demo/report.json).
In total, 238 images pass automatic checks. Seven images were reviewed and [published with hashes](../../images/lot123/selection.json).
Other images and full logs remain in `D:/SW233-work/vis123` on the test computer.
Native reports precede rewording of the final advice in the error message; the rejection reason is unchanged.

## Limits and next work

The origin of spontaneous startup minimization remains unknown. Requesting a normal window did not prevent every observed rejection.
State can change between checking and capture; the image guard therefore remains essential.
Extending window checks to each direct legacy-tool request remains to be done.
Reproduction on another computer, attribution of earlier rejections and beginner reader testing remain open.
Full video review and physical validations remain open. Aircraft version remains **0.1.0-alpha.33**.

All 212 automated tests pass. Translation checks verify 68 FR/EN pairs.
