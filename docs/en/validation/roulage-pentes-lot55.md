# DIM-53d · Rolling on slopes — batch 55

[Français](../../validation/roulage-pentes-lot55.md) · English

**Audience:** contributors familiar with coordinates and Python tools.
**Date:** 2 December 2026. **FlightGear:** 2024.1.7. **Version:** unpublished 0.1.0-alpha.4.
Prior plan: `19c3da8`. Correction: `8e4c338`.

## Result and cause

The program updated the tyre every 0.05 seconds.
Physical contact could change before the next drawing update.
The wheel then stayed too low at first contact, or too high after a bounce.
The correction updates displacement once per frame.
It retains the geometry calculation, dimensions and simulation forces.

| Ramp | Maximum penetration before | Maximum penetration after | Maximum speed after |
|---|---:|---:|---:|
| Longitudinal descent, 25° | 74.970 mm | < 0.001 mm | 16.32 knots |
| Initial climb, 25° | 47.254 mm | < 0.001 mm | 9.72 knots |
| Cross-slope, 25° | 36.893 mm | < 0.001 mm | 4.98 knots |
| Horizontal | Not repeated in this batch | < 0.001 mm | 4.95 knots |
| Opposite cross-slope, 25° | Not repeated in this batch | < 0.001 mm | 4.99 knots |
| Two axes, +20°/+20° | Not repeated in this batch | < 0.001 mm | 14.79 knots |
| Two axes, −20°/−20° | Not repeated in this batch | < 0.001 mm | 7.78 knots |

These numbers compare displayed displacement with tyre vertices projected onto the measured plane.
They do not measure real-tyre accuracy.
Maximum absolute error after correction is about 0.00056 mm.
All seven corrected trials produce zero displacement for every airborne sample.
The old package sometimes retained displacement: up to 48.60 mm in the compared cases.

## Protocol

- Old package: source `45c3b50`, with the batch 54 correction.
- New package: the same source, with `gear.nas` updated every frame and bilingual comments.
- Scene: seven 50 m × 50 m gridded planes, central altitude 60 m, calm air.
- Start: central position, zero speed, attitude set by the plane; JSBSim physics then evolves freely.
- Impulse: 8.4 feet per second after 0.5 simulation seconds.
- Duration: three seconds, sampled at the start of each frame; the observed state belongs to the completed frame.
- Independent check: project AC3D tyre vertices without copying the Nasal formula.
- Capture: clock paused at the end of sampling; unedited native image.
- End: close the process created by the launcher, including after an error.

Corrected trials contain 176 to 181 samples each.
Airborne samples are counted separately from measurable contacts.
The glider can bounce or reverse. Ground speed does not prove rolling without sliding.
Coordinates allow movement and path bounds to be checked.
The origin stays within 15.36 m of the ramp centres. No path reaches an edge 25 m away.

Exploratory trials with the clock left paused were excluded.
Early captures taken while the clock still ran after sampling were also excluded.
The final protocol explicitly sets `/sim/freeze/clock` before capture.

## Images and data

See [illustrated workshop 34](../construction/34-roulage-pentes.md).
Published captures show horizontal and longitudinal cases from the final protocol.
Attempted lateral views were blocked by the wing or ramp; they are not usable visual evidence.
Their native measurements remain in the [complete data](../../validation/roulage-pentes-lot55.json).

## Checks and limits

The 90 local tests passed at the time, including process cleanup after success or failure.
The workshop 32 recipe exactly reconstructs the delivered Nasal file.
[Additional native checks](../../validation/roulage-controles-lot55.json) passed: 34 slope calculations, 24 flat-ground calculations and 14 canopy checks.
Source and commit sign-off checks passed. GitHub follow-up is recorded in the ROADMAP.

The local measurement assumes a plane beneath all five probes.
This batch does not validate stones, holes, kerbs or abrupt slope changes.
The tyre remains rigid; springs and friction remain simulation estimates.
Wing-tip supports were provisional at this stage, before EXT-47b and DIM-53b.
The canopy silhouette remains subject to the maintainer’s visual acceptance.

## References and writing

Maintenance-manual PDF page 20 / A12 was reviewed during this batch.
It confirms stations 66.34, 88.75 and 285.0 inches for example aircraft 369.
Main-wheel to tail-wheel spacing is 196.25 inches, or 4.98475 m.
It confirms neither the modelled tyre’s 0.245 m radius nor its 0.075 m half-width.
Ramp angles are test choices, not manufacturer settings.
See [manual identification and limits](../../references/manuel-stations-369.md).

[FlightGear signal documentation](https://wiki.flightgear.org/Using_listeners_and_signals_with_Nasal) describes the start-of-frame signal and a zero-delay per-frame loop.

Images have captions and alternative text. Commands remain copyable.
A tutorial trial with a child and a published-page accessibility audit have not been performed.
No overall compliance with the requested standards is claimed.
