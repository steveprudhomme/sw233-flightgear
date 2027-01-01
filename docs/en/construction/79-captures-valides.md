# 79 — Reject empty captures

[Français](../../construction/79-captures-valides.md) · [Contents](README.md)

**Audience:** people who check the model. **Goal:** prevent an empty image from becoming evidence.
**Requirements:** Python, project dependencies and FlightGear for live tests.
The VIS-81.7 plan was committed as `6e32ebe` before the changes.
The model stays at version 0.1.0-alpha.33. This stage fixes capture tools.

## Understand the check

A capture is an image from FlightGear. A uniform image shows only one colour.
The shared check is in `tools/capture_validation.py`.
`Session.screenshot` applies it before it sends bytes to the test tools.
Bytes are the file data. Accepted captures remain unchanged.

The check rejects:

- empty, unreadable or truncated data;
- a width below 320 pixels or a height below 180 pixels;
- an image with more than 16,777,216 pixels;
- formats other than JPEG and PNG;
- a uniform image, including a fully transparent image.

The minimum excludes thumbnails; it is not an aircraft dimension.
Transparency is examined against a black background.
No automatic retry replaces the expected image with a later image.
An error stops the test. The winch and aerotow tools write a failure report, then close their session.
Valid captures already produced remain available; the overall report still records failure.

## Repeat the checks

From the repository root:

1. Run the targeted tests.

```powershell
python -m unittest discover -s tests -p test_capture_validation.py -v
```

2. Check that all seven tests pass.
3. Run the winch test with a new output folder.

```powershell
python -m tools.cable_bench --fgfs 'C:/Program Files/FlightGear 2024.1/bin/fgfs.exe' --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 --aircraft D:/SW233-work/vis116/package/Aircraft --scenery C:/Users/steve/FlightGear/Downloads/TerraSync --output D:/SW233-work/vis118/winch --nose-view
```

4. Wait for FlightGear to close.
5. Run the aerotow test in another new folder.

```powershell
python -m tools.aerotow_bench --fgfs 'C:/Program Files/FlightGear 2024.1/bin/fgfs.exe' --fg-root C:/Users/steve/FlightGear/Downloads/fgdata_2024_1 --aircraft D:/SW233-work/vis116/package/Aircraft --scenery C:/Users/steve/FlightGear/Downloads/TerraSync --output D:/SW233-work/vis118/aerotow-repeat
```

6. Open `report.json` in each folder.
7. Check for `passed: true` and `session_closed: true` in an accepted test.
8. Examine each image to check its framing.

These paths describe the test machine. Adjust them for your installation and choose new folders for each test.

## Live results

FlightGear 2024.1.7 produced a 1 × 1 pixel image in the first aerotow test.
The check rejected it without fault injection. No image was saved in that folder.
The [rejection report](../../images/lot118/rejected/report.json) contains `passed: false`, the bilingual message and `session_closed: true`.
A separate second launch passed. The image production fault remains intermittent; its cause is not established.

| Check | Result |
|---|---|
| Targeted tests | 7 passed: decoding, size, uniformity, transparency, unchanged bytes and no retry |
| Full suite | 188 tests passed |
| Python style and tutorial rebuild | Passed |
| Native winch | 4 accepted captures; session closed |
| First aerotow test | 1 × 1 image rejected; zero saved captures; session closed |
| Second aerotow test | 6 accepted captures; session closed |
| Visual review | 10 images at 1280 × 720 examined; nose and hook visible |

![Before winch release: the cable reaches the hook area below the nose.](../../images/lot118/winch/rear-attached.jpg)

Accepted original capture: the winch cable is visible before release.

![After winch release: the hook remains visible and the cable is gone.](../../images/lot118/winch/rear-released.jpg)

Accepted original capture after release.

![Accepted view from the second aerotow test: nose, hook and FlightGear messages.](../../images/lot118/aerotow/rear-attached.jpg)

The aerotow image shows a readable scene. It does not prove cable tension on its own.
See the [winch measurements](../../images/lot118/winch/report.json), [aerotow measurements](../../images/lot118/aerotow/report.json)
and [size and hash record](../../images/lot118/validation.json).
A hash lets you check that a file has not changed.

## Troubleshooting and limits

If the message says “Capture too small”, read the report before you repeat the test.
Check that the FlightGear window displays the scene. Then repeat the test with a new output folder.
Do not replace images from a failed report with images from another test.

An almost uniform image or a wrong view can still pass. Visual review remains necessary.
Older tools that access the image server directly still need this check.
This stage does not check hook dimensions, the physical keyboard or a tow flight.
The maintenance manual does not define capture quality criteria; no geometry changes here.
A trial with a beginner and a full accessibility audit remain open.
