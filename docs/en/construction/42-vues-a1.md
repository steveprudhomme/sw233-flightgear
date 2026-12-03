# 42 · Compare the top and front with the manual

[Français](../../construction/42-vues-a1.md) · English

**Audience:** people comparing the glider shape.
**Goal:** identify differences without distorting the drawing to hide them.
**Prerequisite:** recognize wings, fuselage and tail surfaces.

## Choose the reference

Maintenance manual sheet A1, PDF page 10, shows top and front views of the glider.
It also contains a side view and a cockpit view. It has no complete underside view.
The page title is “General Arrangement”. Written dimensions on A2 retain priority.

The [archived sheet](../../images/lot66/manual-a1.png) measures 1855 × 2400 pixels.
The [alignment report](../../images/lot66/a1-alignment.json) provides hashes, anchors and transforms.
A hash lets you check that the source file is unchanged.

## Read the top comparison

1. Find the manual’s black outline.
2. Find the alpha.9 model’s colored outlines.
3. Compare the nose, wings and tail.

![Top view: wings largely follow the drawing, but the colored tail is angular and displaced.](../../images/lot66/a1-top-overlay.png)

*Figure 1 — Projection without perspective. Brown: wings; pink: body and tail; blue: glazing; green: gear and struts.*

Alignment uses leading edges at both wing tips. Their separation is 15.5448 meters in the model.
Both axes use the same scale. Length and width are not independently stretched.
The scale is approximately 100.68 pixels per meter. Four pixels of reading uncertainty represent approximately four centimeters.
This estimate does not cover possible scan distortion.

Wings and nose broadly follow the drawing. The body appears wider around the cockpit.
The horizontal tail has clipped corners; the manual shows rounded ends.
Its outline is also displaced forward. Its width remains close to the drawing.
These observations guide the next correction; they are not manufacturer dimensions.

## Recognize the truncated front-view wing

![Corrected front view: aligned fuselages, complete half-wing on the right and model wing extending beyond the left cut.](../../images/lot66/a1-front-overlay.png)

*Figure 2 — Corrected alignment on the center and complete half-wing. The left cut is not a wing tip.*

The maintainer identified the wing cut in A1. The first comparison incorrectly treated that cut as a wing tip.
Its alignment and off-center fuselage conclusion were incorrect.
The corrected anchors are the center near (574, 1264) and complete tip near (1359, 1255) pixels.
The model center anchor uses the upper wing-root height. The root joins the wing to the fuselage.
The 7.7724-meter half-span gives approximately 101 pixels per meter, close to the top view's 100.68 pixels per meter.

The fuselages now align. The model remains slightly wider; struts and wing thickness also show differences.
Four pixels represent approximately four centimeters. Scan distortion, thick lines and the center anchor add unquantified uncertainty.
These outlines are visual references; written manufacturer dimensions retain priority.

## Examine the underside

![Model-only underside projection, with the skid, wheels and struts shown in green.](../../images/lot66/underside-model-only.png)

*Figure 3 — Model only: no complete manufacturer underside drawing is overlaid.*

This projection shows all groups, including parts normally hidden by opaque surfaces.
It locates components. It does not replace a realistic image or an underside drawing.

## Reproduce the images

From the repository folder:

```powershell
python -m tools.orthographic_overlay --scan docs/images/lot66/manual-a1.png --output build/comparaison-a1
```

The folder contains FR/EN sheets and the alignment report.
Alpha.9 geometry remains unchanged during this diagnostic.
Complete front and underside comparisons remain open.

## Check rendering in FlightGear

![Top view in FlightGear, clearly showing clipped horizontal-tail corners.](../../images/lot66/top.jpg)

*Figure 4 — Native alpha.9 capture in FlightGear 2024.1.7. Perspective prevents direct measurements against the drawing.*

[Front](../../images/lot66/front.jpg) and [underside](../../images/lot66/bottom.jpg) views complete this examination.
The [session report](../../images/lot66/views-native.json) records camera angles. The created process is closed.
