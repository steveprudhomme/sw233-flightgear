# 65 — Identify the panel behind the head

[Français](../../construction/65-protection-tete.md) · [Contents](README.md)

**Audience:** cockpit reviewers. **Goal:** distinguish the seat backrest from the upper grey panel.
**Preparation:** read the [position survey](64-dossier-passager.md). Use the alpha.23 package, Python and Pillow.

## Review the manual

B22/B23, PDF pages 45–46, names the upper assembly **Head Protector**, reference 33326-1.
It includes panel 33326-7 and padding 33326-11.
The drawing shows a half-moon opening with edge trim referenced 33326-15.
The table gives “14.00” for this trim. This does not give the opening diameter.

Wing-root liners are two separate assemblies: 33326-3 on the left and 33326-4 on the right.
Their panels have references 33326-9 and 33326-10.
B15/B16 separately shows rear backrest 22D328-5 and its cushions.
The model name `dossier-arriere-moule` therefore combines visible functions that the manual distinguishes.

The empty-cabin photograph supplied by the maintainer shows a rounded head shape, wider shoulders and a black half-moon opening.
It also shows a blue cushion lower down. Perspective prevents a reliable moulding-depth measurement.
These plates establish neither the proposed left ventilation function nor the laminated chart identity.

## Inspect the model

1. Extract the alpha.23 package into a working directory.
2. Run the command from the repository root, with adapted paths.

```powershell
python -m tools.head_protector_survey --mesh D:/SW233-work/release-87/package/Aircraft/SW233/Models/sw233.ac --output docs/images/lot89
```

3. Open the side, top and front views in the generated image.
4. Read the central section in `survey.json`.

**Expected result:** two FR/EN images and a report. Each view fits its frame; compare numerical values.

![Three views of the exported grey panel, with its black half-moon opening, strap and fittings.](../../images/lot89/head-protector-en.png)

The panel is 0.660 m wide and approximately 1.010 m high in the model.
Its depth varies by 65.54 mm between mesh extremes.
The represented half-moon is 130 mm wide and 65 mm high.
These are modelling choices, without corresponding manufacturer dimensions found in B22/B23.
The central section uses exported vertices; it stops at the strap opening.

## Check the FlightGear view

Early trials read back 220° for a requested 180° direction.
FlightGear’s `defaults.xml` enables a head limit of 140° on each side.
The `Nasal/view.nas` code applies this limit and a lateral displacement.
These values explain the initial framing. The SW233 model is unchanged.

For this dedicated session only, add this FlightGear launch option:

```text
--prop:/sim/view[0]/config/limits/enabled=false
```

The last session reads back 180°; an assertion checks each capture.
Five sessions were closed. Four final images show the panel with and without occupants.
Images are static trials with an open door, not flight validation.

![Corrected interior view: the grey panel is centred, but its lighting remains dark.](../../images/lot89/final/cabin-180-0-crew-0.jpg)

The [final report](../../images/lot89/final/report.json) retains requested and read-back values.
The [earlier retained report](../../images/lot89/report.json) shows the previous camera difference.
Framing is resolved. Dark lighting still hides moulding and half-moon details.

## Required follow-up

Compare the panel under controlled lighting before any shape correction.
Check face normals, materials, the half-moon and cushion; keep depth estimates explicit.
Preserve the distinction between backrest, head protector and wing-root liners in the future correction.
Geometry remains unchanged at **0.1.0-alpha.23**. This survey certifies neither dimensions nor a real protective function.
Work is saved at the requested threshold of 50% weekly quota remaining.

## Normal-direction check — VIS-79B.5

A normal indicates the front side of a mesh face.
In our axes, a panel face directed toward the pilot must point toward negative x.
The [normal report](../../images/lot89/normals.json) retains the checked file hash.

| Group | Toward nose | Toward tail | Degenerate triangles |
|---|---:|---:|---:|
| Grey panel | 3336 | 62 | 2 |
| Half-moon backing | 0 | 31 | 0 |
| Strap | 6 | 0 | 0 |

A degenerate triangle has zero or almost zero area; it does not form a useful surface.
Most of the main panel faces the pilot. Reversing the entire panel would therefore be incorrect.
Faces added around the half-moon and its backing require a local orientation correction.
This geometry survey does not prove that these faces explain all the darkening in FlightGear.
The next stage must correct the affected faces, then compare rendering under the same lighting.
This survey does not modify geometry.
