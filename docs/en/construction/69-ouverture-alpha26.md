# 69 — Check opening after the moulding change

[Français](../../construction/69-ouverture-alpha26.md)

**Audience:** model reviewers. **Goal:** check controls after alpha.26.

The model remains at version 0.1.0-alpha.26. This stage changes no geometry or control.
The existing `tools/canopy_bench.py` bench produced 30 images: five positions, three views, with and without occupants.
All 14 native assertions pass, including ground opening, airborne refusal, pause, repeated commands and closing.
The poses use a null flight model. They are not flight tests.

![Canopy halfway open, exterior view without occupants.](../../images/lot93/exterieur-equipage-0-050.jpg)

The exterior view shows frame movement. It does not measure hidden clearances.

![Cockpit view at full opening: the canopy is largely outside the frame.](../../images/lot93/cockpit-equipage-1-100.jpg)

The cockpit framing cannot verify all contacts. VIS-79D remains open.
Aim a camera at the hinge and occupants before drawing a conclusion.
The first session produced an empty image, which the check rejected. The second produced all 30 images.
Both FlightGear sessions were closed.

The [native report](../../images/lot93/canopy-report.json) retains positions and image hashes.
Real dimensions and travel still require confirmation, as stated in previous stages.
