# 48 — Add wing twist

[Français](../../construction/48-vrillage.md)

Alpha.13 adds the angle variation from J1, PDF page 236.
Twist decreases the chord angle towards the wingtip.
The central junction retains its previous position.

## Understand the two roots

The J1 table starts 2 inches from the centerline. Our visible panel starts at 0.44 m, about 17.32 inches.
Interpolating the table gives 0.193° of twist at this visible root.
The change from this root to the tip is therefore about **2.807°**, rather than 3°.
The manufacturer value remains 3° between stations 2 and 306 inches.

| Section | Measured angle in the model frame | Change from visible root |
| --- | --- | --- |
| Visible root, 0.44 m | 9.885° | 0° |
| Station 135.5 inches | 8.394° | 1.492° |
| Station 306 inches | 7.078° | 2.807° |

These absolute angles remain model values. They do not replace manufacturer incidence values of 4°, 2.315° and 1°.
Absolute incidence, dihedral and the NACA section still require separate correction.

![A1 comparison: twisted wings and four dive brakes shown in purple.](../../images/lot75/a1-top-overlay.png)

## Check moved parts

1. Observe both wings from the front view.
2. Check wheel attachments below the wingtips.
3. Open the dive brakes and observe upper and lower panels.

![Native FlightGear view: central junction retained and symmetrical wingtip wheels.](../../images/lot75/front.jpg)

Wheel assemblies rotate rigidly around the same local reference.
Their ground contact points follow the exported tyres.
Aerodynamic coefficients remain unchanged. Ground contact positions change.
Dive brake axes follow the repositioned hinges.
Their thin panels remain approximate: recesses, linkages and cutouts are not yet detailed.

## Repeat checks

```powershell
python -m tools.wing_angles --output build/angles.json
python -m unittest discover -s tests
```

The twist test reads exported mesh angles and compares them directly with interpolated J1 values.
Wheel tests check diameter, symmetry, attachments and ground contact points.
Tutorial reconstruction checks that recipes produce identical files.

Captures use FlightGear 2024.1.7 with imposed positions, without a piloted flight test.
Test sessions are closed after capture.

The full suite passes: **139 tests**. Eighteen dive brake positions are checked across three rendering modes.
Four additional captures light the underside by inverting the model. This setting serves visibility only.

![Upper dive brakes open after twist correction.](../../images/lot75/close-original-upper-1.jpg)

![Lower dive brakes open, with the model inverted to light the underside.](../../images/lot75/lit-original-underside-lit-1.jpg)
