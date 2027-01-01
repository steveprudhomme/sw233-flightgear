# 80 — Protect legacy capture tools

[Français](../../construction/80-captures-anciennes.md) · [Contents](README.md) · [Rejection rules](79-captures-valides.md)

**Audience:** people who check the model. **Goal:** reject an empty image before saving it.
**Requirements:** the project Python environment, installed dependencies and FlightGear for live tests.
The VIS-81.8 plan was committed as `4b7f4ae` before the changes.
The model stays at version 0.1.0-alpha.33. No aircraft dimensions change.

## What changes

All 24 legacy tools in the [inventory](../../images/lot119/inventory.json) now use the shared `validate_capture` check.
This includes captures of instruments, occupants, the canopy, wings and recorded sequences.
The check runs after reading the data, before writing the image.
Each tool retains its stricter resolution rules.
An accepted image keeps its original data. No automatic retry hides a rejection.

Empty, unreadable, truncated, undersized or uniform files are rejected under the rules in [workshop 79](79-captures-valides.md).
Legacy tools retain their launch methods: some are scripts, others are Python modules.
All 24 help commands were checked with the project dependencies.

## Repeat the tests without FlightGear

From the repository root:

1. Run the legacy capture path tests.

```powershell
python -m unittest discover -s tests -p test_legacy_capture_validation.py -v
```

2. Check that all four tests pass.
3. Run the scene restoration tests.

```powershell
python -m unittest discover -s tests -p test_visual_demo.py -v
```

4. Check that all four tests pass.

The tests simulate responses received by the JPEG and PNG tools.
They check rejection before writing, unchanged valid images and restored settings.
An inventory check detects direct access without nearby validation. It does not replace live testing of every tool.
The valid sample in the older tests now has two colours.
A separate test checks that a uniform image stops capture and restores the scene.

## Repeat the live test

The [archived script](../../images/lot119/run_native.py) records the exact paths and setup used for the final test.
It starts a static scene with `--fdm=null`. This setting disables flight calculation.
It explicitly enables pause and initializes display values required by the legacy PNG tool.
These values help display the model; they are not physical measurements.

1. Adjust the script paths for your installation.
2. Choose an output folder that does not exist.
3. Run the script from the project Python environment.

```powershell
python docs/images/lot119/run_native.py D:/SW233-work/vis119/replay
```

4. Open `report.json` in the output folder.
5. Check for `passed: true` and `session_closed: true`.
6. Open the images in the `jpeg` and `png` folders.
7. Check that the glider appears in each view.
8. Open `png/checks.json` to check for `restored: true`.

The script closes only the process it started, including after failure.
The tools alone use an existing session: they do not close a window owned by another person.

## Results and evidence

| Check | Result |
|---|---|
| Full suite | 193 tests passed |
| Python style and tutorial rebuild | Passed |
| Help commands | 24 tools loaded with their dependencies |
| Live JPEG rejection | 1 × 1 response rejected before writing; session closed |
| Accepted live test | FlightGear 2024.1.7: 1 JPEG and 10 PNG images at 1280 × 720 |
| Restoration | PNG settings restored; all owned sessions closed |
| Visual review | All 11 images show the model in the requested views |

The first two launches reported incomplete setup: pause was off, then display values were not initialized.
The script was corrected. The third launch detected a real 1 × 1 pixel response.
The fourth launch passed. No image fault was injected in these live tests.

See the reports: [pause](../../images/lot119/native-report.json), [initialization](../../images/lot119/native-repeat-report.json),
[1 × 1 rejection](../../images/lot119/native-final-report.json) and [accepted test](../../images/lot119/native-valid-report.json).
Rejected images were not replaced in their folders with images from another test.

![Accepted JPEG capture: yellow and blue glider in a three-quarter view above the terrain.](../../images/lot119/jpeg/exterior.jpg)

Original image from the legacy preview tool, without retouching.

![Accepted PNG capture: top view of the glider with a checkerboard on the wings.](../../images/lot119/png/grid-top.png)

The checkerboard helps inspect the texture. This image checks the PNG path.
The [size and hash record](../../images/lot119/validation.json) identifies all eleven checked files.

## Checks still needed

All 24 tools use shared validation; two ran in FlightGear during this stage.
The other full scenarios still need a replay before their FlightGear behaviour can be certified.
The cause of 1 × 1 responses is still unknown. The check detects them but does not repair rendering.
A non-empty image can show the wrong view. Each new piece of evidence needs visual review.
This stage does not validate model dimensions, the physical keyboard, a full winch launch or a tow flight.
A trial with a beginner and an accessibility audit remain open.
