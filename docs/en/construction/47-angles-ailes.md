# 47 — Measure angles before correcting the wing

[Français](../../construction/47-angles-ailes.md)

The alpha.12 model does not yet reproduce the J1 wing twist.
Twist is the change in chord angle between the root and the wingtip.

![J1 drawing: manufacturer stations, incidence, twist and dihedral.](../../images/lot71/manual-j1.png)

## Compare values

| Quantity | Alpha.12 mesh | J1 drawing, PDF page 236 |
| --- | --- | --- |
| Chord angle, model frame | About 9.885° at all three sections | Verify the manufacturer frame before absolute comparison |
| Angle decrease towards the tip | About 0° | 3° |
| Published incidence | Not applied | 4°; 2.315°; 1° |
| Incidence stations | Visible root at 0.44 m | 2; 135.5; 306 inches |
| Slope of the 30% chord line | 1.128° then 1.818° | Specified dihedral: 1°30′ |

The 30% chord line gives an approximate reference for the spar, the internal wing beam.
It does not prove the actual spar position in our approximate section.
The mesh slope varies; the drawing specifies constant dihedral.

## Repeat the measurement

1. Open a terminal at the repository root.
2. Run this command.

```powershell
python -m tools.wing_angles --output build/angles.json
```

3. Read the values in `build/angles.json`.

The report reads exported vertices without reusing generator angles.
It records the mesh hash to identify the measured version.
Detailed values are archived in [the alpha.12 report](../../images/lot73/angles.json).

## Correct in a verifiable order

Relative twist can be corrected without claiming to know the absolute fuselage incidence.
Then check dive brakes, wheels, struts and the canopy junction.
The visible root does not coincide with the 2-inch station in the J1 table.
Keep this difference explicit during alignment.
The NACA 43012A section needs its own source; a generic section is insufficient.

This stage measures the existing model. It changes neither geometry nor flight parameters.
The FlightGear captures in workshop 46 still apply to the same mesh.
