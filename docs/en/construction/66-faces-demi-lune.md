# 66 — Correct half-moon faces

[Français](../../construction/66-faces-demi-lune.md) · [Contents](README.md)

## Result

Version **0.1.0-alpha.24** corrects face orientation around the strap opening behind the head.
A normal indicates the front side of a face. A degenerate triangle has zero or almost zero area.

| Item | Before | After |
|---|---:|---:|
| Panel triangles facing aft | 62 | 0 |
| Backing triangles facing aft | 31 | 0 |
| Degenerate panel triangles | 2 | 0 |

The junction now uses explicit triangles facing the pilot. The two zero-area triangles at the crown are omitted.
Only the half-moon backing orientation changes. The strap stays unchanged.
Bounds and surface areas remain identical. The other 120 package groups remain unchanged.
The [geometry report](../../images/lot90/comparison.json) retains before and after measurements.

## Compare in FlightGear

![Before, then after: centred grey panel viewed from the cockpit without occupants. The panel remains dark after correction.](../../images/lot90/comparison-en.jpg)

Four new captures repeat the alpha.23 baseline camera: heading 180°, pitch 0° or −15°, with and without occupants.
Date, time and scene settings are repeated; clouds can vary between sessions.
The [native report](../../images/lot90/report.json) retains readback values. The FlightGear session was closed after capture.

The panel remains dark. The geometry correction is verified; moulding accuracy and lighting still require inspection.
Maintenance manual plates B22/B23 identify the parts but do not supply all their dimensions here.
This correction therefore preserves existing dimensions; it does not certify them.

## Repeat the check

1. From the repository root, run the face check.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Check that the test ends with `OK`.
3. Read the recipe in [Build the forward shapes](../../construction/24-formes-avant.md), then rebuild the workbook using its instructions.

The existing suite passes its 166 tests. The new face check also passes.
A complete workbook reconstruction reproduces the corrected model.
