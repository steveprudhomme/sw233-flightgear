# Diagnose 1 × 1 pixel captures

[Français](../../construction/83-diagnostic-captures.md) · [Workshop index](README.md)

**Audience:** people who check capture tools.
**Goal:** identify a rejected capture and retain its observable cause.
**Requirements:** Windows, FlightGear 2024.1.7, the SW233 alpha.33 package, Python and project development dependencies.

## Main result

Minimizing the FlightGear window produces 1 × 1 pixel HTTP responses in both controlled tests.
Restoring that window returns captures to 1280 × 720 in the same session.
A minimized window remains on the taskbar, but its contents are no longer displayed normally.
HTTP is the protocol that the tool uses to request an image from the local simulator.

The frame counter keeps advancing during the failure. Completed loading and an additional delay therefore do not guarantee a usable capture.
JPEG and PNG show the same failure. The server already sends a tiny image; the client does not resize it.

This demonstrates a reproducible cause on this computer. It does not attribute every earlier rejection to that cause.
The reason for intermittent minimization at startup remains unknown.

## Method and results

The VIS-81.11 plan was committed before testing: `e830a8b`.
The new `tools.capture_diagnosis` tool requests eight images on a fixed schedule: two formats at 0, 3, 10 and 20 seconds.
It records actual times; a slow request can delay later requests.
Each response keeps its status. A later success never erases an earlier rejection.

| Sessions | Conditions | Accepted captures | Rejected responses |
|---|---|---:|---:|
| run1 | First recorder version; stopped on a missing property | 0 | 0 |
| run2–5 | Observation without changing the window | 24 | 8 |
| run6–8 | Visual setup used by the legacy tools | 24 | 0 |
| run9–12 | Observation with Windows window-state recording | 24 | 8 |
| run13–14 | Restore, minimize, then restore the window | 12 | 4 |
| Total | 14 closed sessions; 13 complete series | 84 | 20 |

The first stop is retained as a diagnostic error, not a 1 × 1 capture.
The final version reports missing properties without stopping probes.
These small groups cannot establish a failure rate or a protective effect of visual setup.

In run9, all eight rejections correspond to a minimized window with a 0 × 0 client area.
Startup properties still show 1280 × 720. They are insufficient to determine the actual window state.
In run4, this state was not yet recorded: attribution remains open.

| Tests run13 and run14 | Action | Measured window | JPEG and PNG response |
|---|---|---|---|
| Around 3 seconds | Restore | Not minimized, 1280 × 720 | Accepted, 1280 × 720 |
| Around 10 seconds | Minimize | Minimized, 0 × 0 | Rejected, 1 × 1 |
| Around 20 seconds | Restore | Not minimized, 1280 × 720 | Accepted, 1280 × 720 |

![Cockpit and instruments visible before window minimization in run13.](../../images/lot122/run13/accepted/03-jpg.jpg)

Before minimization: original 1280 × 720 capture.

![Cockpit visible again after restoring the same window in run13.](../../images/lot122/run13/accepted/20-jpg.jpg)

After restoration: rendering is usable again. All four published JPEG images from run13 and run14 were visually reviewed.
All 84 accepted images passed the automatic guard; they were not all visually reviewed.
Rejected images are not enlarged or presented as visual evidence.

## Repeat the diagnosis

1. Open PowerShell at the repository root.
2. Select an output directory that does not yet exist.
3. Adjust the command paths for your installation.
4. Run the following command.

```powershell
python -m tools.capture_diagnosis `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 `
  --package D:/SW233-work/vis116/package `
  --scenery C:/Users/steve/FlightGear/Downloads/TerraSync `
  --output D:/SW233-work/vis122/replay `
  --window-cycle
```

5. Wait for the tool to close its session.
6. Open `report.json` in the output directory.
7. Check that `completed` and `session_closed` are `true`.
8. Compare dimensions and the visible window’s `minimized` state for each response.
9. Check rejections in `rejected` and accepted images in `accepted`.

With `--window-cycle`, the tool changes only the visible window of the process it just created.
Without this option, it observes the window without changing it. `--prepare-visuals` applies legacy visual setup in this dedicated session.
The exit code is **1** if any response is rejected, even when diagnosis completes.
Thus, controlled cycles end with `all_accepted: false`. They demonstrate the failure; they are not successful capture runs.
An occupied port or multiple visible windows prevent control of an ambiguous session.

## Evidence and technical explanation

See the [session summary](../../images/lot122/summary.json), [spontaneous run9 case](../../images/lot122/run9/report.json)
and controlled cycles [run13](../../images/lot122/run13/report.json) and [run14](../../images/lot122/run14/report.json).
Each published subdirectory contains its report and a network-log excerpt.
Rejected responses remain unchanged in `.bin` files, with their SHA-256 hashes in the report.
A hash can check that a file has not changed.
Other images and full logs remain in `D:/SW233-work/vis122` on the test computer.

The [reviewed FlightGear code](https://github.com/FlightGear/flightgear/blob/1a90b46e105f835299f85e63e735d4351850a60e/src/Network/http/ScreenshotUriHandler.cxx)
selects a camera by render order, then reads the current rendering area to produce the HTTP image.
The rendering area, called a *viewport*, determines the dimensions read.
This explains why startup dimensions do not guarantee response dimensions.
The [source reference](../../images/lot122/source-review.json) identifies a revision of the 2024.1 branch, without certifying the installed binary’s exact provenance.
Internal camera instrumentation was not performed.

## Next work and limits

The shared rejection guard is unchanged. Regular tools add no silent retries.
Before a manual capture, restore the FlightGear window and check that it displays the simulator.
After rejection, retain the report and start a separately identified test.
Do not relabel the first test as successful.

Still open: the origin of startup minimization, attribution of earlier rejections and explicit prevention in launchers.
Reproduction on other computers, exhaustive video review, physical validations and beginner reader testing remain open.
The aircraft version remains **0.1.0-alpha.33**. This change adds diagnostics; it does not modify the model.

All 205 automated tests pass, including eight tests of the new diagnostics. All 67 FR/EN pairs pass the translation check.
