# 67 — Inspect the grey panel under different lighting

[Français](../../construction/67-eclairage-panneau.md) · [Contents](README.md)

**Audience:** people who inspect the cockpit. **Goal:** distinguish a dark panel from missing moulding.
**Preparation:** use FlightGear 2024.1 and compare the alpha.24 and alpha.25 packages.

## Understand the correction

A surface facing away from the sun receives less direct light.
The first camera setup therefore hid almost all relief. Turning the aircraft already reveals the moulding in alpha.24.

Alpha.25 applies a matte grey material only to `dossier-arriere-moule`.
The diffuse component describes its response to direct light. The ambient component controls its response to general light.
Both use red, green and blue values of 0.55 / 0.58 / 0.60.
Reflection uses 0.05 per channel and a shininess of 8. These are rendering choices, not paint measurements.
Emission stays zero: the panel does not produce its own light.
The black half-moon material, strap and other parts remain unchanged.

## Compare images

![Before and after, aircraft heading 0 then 180 degrees. Grey becomes easier to see; relief still depends on sunlight.](../../images/lot91/comparison-en.jpg)

Captures use the same interior camera, turned 180 degrees, with an 85-degree field of view.
The aircraft is tested at headings 0, 90, 180 and 270 degrees. Daytime is 16:45 UTC on 21 June 2026.
Scene settings are repeated; clouds can vary between sessions.
The flight model is disabled for these poses. These are not flight tests.

![Half-opacity overlay of before and after images at heading 180 degrees: panel outlines remain aligned.](../../images/lot91/overlay-en.jpg)

The overlay retains both images' pixels and framing. No drawing deformation is applied.
The [comparison report](../../images/lot91/comparison.json) confirms identical meshes in both packages.
Mean green-channel intensity rises from 30.00 to 59.51 in the observed shaded region.
This records displayed pixels; it does not measure the real material colour.

![Night test: almost black panel without artificial light emission.](../../images/lot91/night/cabin-yaw-180.jpg)

At 04:45 UTC, the region's mean green intensity drops to 10.00. Night response is retained.
Nine captures and three sessions were completed. Each FlightGear session was closed.
The [before](../../images/lot91/before/report.json), [after](../../images/lot91/after/report.json) and [night](../../images/lot91/night/report.json) reports retain readback values.

## Check moulding against references

Maintenance manual B22/B23, PDF pages 45–46, separates panel 33326-7, padding 33326-11 and grommet 33326-15.
The 14-inch entry concerns that grommet; it does not specify a half-moon diameter.
Empty-cabin photograph DET-06 shows a rounded head area, wider shoulders and a black opening.

| Part | Inspection result | Follow-up |
|---|---|---|
| Head recess | Present, but flatter than DET-06 | Refine after tracing outlines |
| Shoulders | Relief visible under direct light | Compare proportions in an aligned view |
| Half-moon | Black opening and strap passage visible | Real dimensions remain unknown |
| Upper junction | Panel follows the model roof in these views | Validate real shape separately |
| Depth | Total model variation: 65.54 mm | Estimate; no corresponding dimension found |

The lighter colour permits inspection. It does not certify shape.
VIS-79C.3 retains moulding adjustments in ROADMAP. This stage changes no dimensions.

## Repeat the checks

1. From the repository root, run the panel tests.

```powershell
python -m unittest discover -s tests -p test_head_protector_normals.py -v
```

2. Check for `OK`.
3. Rebuild the workbook in a new folder.

```powershell
python -m tools.check_workbook build/workbook-panel
```

4. Compare in FlightGear at two headings and at night.
5. Close FlightGear after capture.

The material recipe is in [configuration](../../construction/04-configuration.md). The test checks local scope and zero emission.
The complete suite passes 168 tests. Workbook reconstruction reproduces delivered sources.

## Update progress records

ROADMAP was compared against workshops, results and GitHub releases.
Completed older tasks are checked with evidence. Unknown dimensions, final acceptance and beginner trials remain open.
CHANGELOG now distinguishes released alpha.12 from stages alpha.4 through alpha.11, integrated without separate releases.
Workshops 64 and 65 are assigned to alpha.24, which includes their documentation.
