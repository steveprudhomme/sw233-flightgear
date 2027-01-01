# 82 — Frame the rear seat and spoilers

[Français](../../construction/82-cadrages-demo.md) · [Contents](README.md) · [Previous results](81-outils-natifs.md)

**Audience:** people who check model images. **Goal:** show the rear harness and spoiler movement.
**Requirements:** the project Python environment, FlightGear, its data, its scenery and the SW233 package.
The VIS-81.10 plan was committed as `a1b3444` before changes.
The model remains alpha.33. Only the presentation tool changes; no part or dimension changes.

## Understand the correction

The script requested a 180° rear rotation without disabling cockpit view limits.
Limits were active during exploratory tests. The lateral view was too low to show the top of the wing.
The script now disables these limits during the presentation, then restores their initial state.
It also sets all three camera positions and restores them after success or failure.
The report stores observed settings for each scene.

The raised view is an inspection camera, not the pilot’s actual eye position.
The values below are simulator settings, not measurements from the maintenance manual.

| Scene | Rotation | Pitch | Field of view | x, y, z position in metres |
|---|---|---|---|---|
| Lateral — spoilers | 105° | −20° | 65° | 0; 1.8; 1.65 |
| Rear — uniform and harness | 180° | −25° | 90° | 0; 0.5; 1.65 |
| Return to front | 0° | −18° | 65° | 0; 0.5; 1.65 |

## Repeat the test

1. Activate the project Python environment.
2. Adapt the paths to your installation.
3. Choose an output folder that does not exist.
4. Run all seven scenes from the repository root.

```powershell
python -m tools.legacy_native_suite `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --package D:/SW233-work/vis116/package `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --output D:/SW233-work/vis121/replay --only visual_demo
```

5. Open `visual_demo/report.json` in the selected folder.
6. Check `passed: true` and `session_closed: true`.
7. Open `visual_demo/captures/record.json`.
8. Check `restored: true` and an empty `restoration_errors` list.
9. Compare `0128.jpg`, `0144.jpg` and `0159.jpg`: spoiler retracted, extended, then retracted.
10. Open `0176.jpg` to inspect the rear seat, uniform and straps.
11. Open `0208.jpg` to check the return to the front instruments.

The runner closes only its own session. A rejected capture stops the test and preserves a failure report.
If a 1 × 1 pixel capture is rejected, keep the evidence and use a new folder for another attempt.

## Compare the images

### Rear seat

![Before: the rear scene shows the frame, wing and sky; the passenger is outside the frame.](../../images/lot120/attempt2/visual_demo/captures/0176.jpg)

Before, lot120: the expected subject is absent.

![After: rear passenger centred, with green straps, buckle and blue cushions visible.](../../images/lot121/0176.jpg)

After, lot121: the view shows the torso and harness. The head remains close to the upper edge.

### Spoilers

![Before: the lateral scene mainly looks below the wing and towards the sky.](../../images/lot120/attempt2/visual_demo/captures/0144.jpg)

Before: the top of the wing cannot be inspected.

![After, retracted spoiler: upper wing surface and opening visible.](../../images/lot121/0128.jpg)

Scene start: commanded position is zero.

![After, extended spoiler: panel raised above the wing.](../../images/lot121/0144.jpg)

Scene middle: commanded position is approximately 0.97. It returns to zero at the end, in `0159.jpg`.
This presentation animation does not measure aerodynamic performance.

## Results and limits

FlightGear 2024.1.7, Windows, 1280 × 720 pixel images.
The seven scenes produce 224 valid images. The report confirms that cameras and changed properties were restored.
The first, middle and last frames of all seven scenes were reviewed: 21 original images, published without editing.
Read the [runner report](../../images/lot121/report.json), [scene report](../../images/lot121/record.json) and [selection](../../images/lot121/selection.json).
Other images remain in `D:/SW233-work/vis121/attempt1/visual_demo/captures` on the test computer.
The runner report keeps their dimensions and fingerprints to identify the files.

Five exploratory sessions preceded the full test. Two rejected a 1 × 1 capture; their local logs remain available.
All six created sessions are closed. The [test log](../../images/lot121/exploration.json) separates exploration from the full scenario.
The intermittent cause of 1 × 1 captures remains open.
Frame-by-frame review before publishing a video, physical validations and beginner testing remain open.

All 197 automated tests pass, including five framing and restoration tests. All 66 bilingual document pairs pass the check.
