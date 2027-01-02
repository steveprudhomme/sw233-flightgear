# 89 — Frame both wing-tip wheels

[Français](../../construction/89-cadrage-roues-aile.md) · [Contents](README.md)

## Goal

Audience: people who check captures with Python and FlightGear.
Show each wing-tip wheel, bracket and spring without cropping the tyre at the image edge.
The VIS-81.17 plan was committed before the correction: `bfd726e`.

## Understand the correction

The camera was too high and too close to show the complete assembly.
Model measurements place its bottom near 0.407 m and its upper attachment near 0.897 m.
These are model coordinates, not new measurements of the real aircraft.
The camera moves down to 0.65 m and 0.50 m farther outward from the wing.
Both sides use symmetrical settings.

| Setting | Before | After |
|---|---:|---:|
| Absolute lateral offset | 8.507 m | 9.007 m |
| Camera height | 0.73 m | 0.65 m |
| Longitudinal offset | 2.50 m | 2.50 m |
| Field of view | 60° | 50° |
| Camera roll | Not forced | 0° |

The field of view describes the view's angular width.
Wheels and brackets do not change. Only framing and the settings recorded by the tool change.

## Replay the views

1. Prepare a dedicated `--fdm=null` session as described in [workshop 87](87-captures-autonomes.md).
2. Replace the PID, port and identifier in the following command.
3. Select a new output folder.
4. Run the command from the repository root.

```powershell
python -m tools.wingtip_bench --port 18367 --capture-pid 12345 --capture-session-id essai-roues --output work/roues-cadrees
```

5. Open `roue--1.jpg` and `roue-1.jpg` in the selected folder.
6. Check that the tyre and bracket remain fully inside each image.
7. Close the dedicated session after testing.

Expected result: two JPEG files and `views.json`, which contains the camera settings.
The PID is the FlightGear process number. The identifier must match the one supplied when starting that session.
The tool does not close the user's session.

## Compare before and after

![Before: negative-side tyre cropped at the bottom edge.](../../images/lot128/before/roue--1.jpg)

Negative side before correction: the tyre bottom extends beyond the image.

![After: negative-side wheel and bracket fully visible.](../../images/lot128/after/roue--1.jpg)

Negative side after correction: a margin remains below the tyre.

![Before: positive-side tyre cropped at the bottom edge.](../../images/lot128/before/roue-1.jpg)

Positive side before correction: framing also crops the tyre.

![After: positive-side wheel and bracket fully visible.](../../images/lot128/after/roue-1.jpg)

Positive side after correction: wheel, bracket and spring are inside the frame.
Signs correspond to the lateral offsets recorded in the report.

## Checks and limits

The standalone command passed in FlightGear 2024.1.7 on Windows, at 1280 × 720 pixels.
Both new images were visually reviewed. All four before/after files pass content and SHA-256 hash checks.
The fixture-created session is closed; no FlightGear process remained after testing.
All 25 targeted capture-protection tests pass. The alpha.33 model remains unchanged.

Evidence: [native report](../../images/lot128/after/report.json), [settings](../../images/lot128/after/views.json),
[model coordinates](../../images/lot128/bounds.json), [hashes](../../images/lot128/images.json) and [archived fixture](../../images/lot128/fixture.py.txt).
The fixture prepares its window before testing; no rejection or new attempt was needed in this batch.
The archived script contains test-computer paths to adapt.

The fuselage and main wheel remain visible behind the part. Shadows limit some details.
Other screen formats, platforms, real dimensions and physical contact remain to be checked.
This framing test does not validate mechanical accuracy or ground behavior.
