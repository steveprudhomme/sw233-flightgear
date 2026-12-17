# 55 — Build the moving ailerons

[Français](../../construction/55-ailerons-mobiles.md)

**Goal:** separate the ailerons, then check their movement and paint in FlightGear.
An aileron helps the glider bank. Its axis is the line around which it rotates.
The prior plan is commit `d249a5c`. This correction prepares **alpha.18**.
The [workshop 54 survey](54-releves-ailerons.md) preserves dimensions and the initial response.

## Separate four assemblies

J48 shows two assemblies per wing: inboard and outboard.
The model separates them at the 224.75-inch station identified on J2.
Nominal limits remain at the 162-inch and 296-inch stations from J1.
Stations give distances from the aircraft center, along the wing.

Each assembly now forms a closed volume with upper and lower skins and closed ends.
The corresponding fixed skin is removed. End planes are perpendicular to the axis.
This keeps end clearance constant during rotation.
An initial cut along the wing direction caused contact; it was replaced before publication.

![Alpha.18 overlaid on A1: four purple ailerons appear along the wing trailing edges.](../../images/lot80/overlay/a1-top-overlay.png)

The overlay retains the workshop 54 reference points.
The general wing outline remains, with small gaps between fixed and moving parts.
The front view retains the method adapted to the truncated wing in A1.

## Separate dimensions from model choices

J49 shows the hinge at the lower leading edge of the aileron.
The model uses one straight axis for both assemblies on each wing.
Its position follows this edge at the endpoints, with a chosen 2 mm downward offset.
This detailed position remains an approximation of the current section, which does not yet reproduce NACA 43012A exactly.

| Item | Value and status |
|---|---|
| Nominal hinge line | Approximately 77.5% chord; checked against J1 widths. |
| Clearance at each end | 3 mm selected for the model; no gap dimension found in the manual. |
| Fixed skin recess | Chosen inclined plane that clears the aileron; slope coefficient 0.85 and 2 mm margin. |
| Nominal travel | 38° up, 18° down; A2 gives a ±2° tolerance. |

**Chord** is the distance from the front edge to the rear edge of a wing section.
Recess slope is a geometric choice. It is not a manufacturer angle or dimension.
The recess creates a visible slot near the hinge. Its shape and width still need detailed photographic comparison.
Hinges, rivets and control rods are not reproduced as separate parts in this batch.

The projected envelope of the four assemblies is approximately **1.6868 m²**, compared with **1.6946 m²** for the manual’s 18.24 ft².
The approximately 0.46% difference includes clearances and splitting choices on the approximate section.
Do not present this measurement as exactly equal to the manufacturer area.

## Check rotation and controls

The exported-vertex check covers 57 positions from −38° to +18°, in 1° steps.
The smallest recess-plane clearance is **1.60 mm**. The end-plane clearance is **3.01 mm**.
The test also checks XML axes and four closed volumes.
This sampled check is not continuous collision proof for the whole aircraft.
The [geometry report](../../images/lot80/geometry.json) preserves results and the mesh fingerprint.

In JSBSim, a positive angle lowers the trailing edge.
A positive command thus lowers the left aileron by 18° and raises the right aileron by 38°.
The opposite command reverses these roles. Out-of-range demands remain limited.
The livery and diagnostic grid copy the same animations as the original parts.

Roll and yaw coefficients now use half the difference between the two angles.
This retains symmetric response despite different upward and downward travel.
Historical numerical coefficients remain unchanged; maximum effective angle increases from 20.05° to 28°.

| Trial at 50 knots, 970 pounds and 5,000 feet | Alpha.17 | Alpha.18 |
|---|---:|---:|
| Bank after two seconds at full positive command | 17.50° | 24.43° |
| Roll rate after those two seconds | 9.81°/s | 13.66°/s |

The negative command gives opposite values, within rounding.
This authority change still needs comparison with reliable flight data.
The [before](../../images/lot80/before.json) and [after](../../images/lot80/after.json) reports describe simulated behavior only.

## Observe in FlightGear

1. Load alpha.18.
2. Select an external view that shows both complete wings.
3. Center the roll control.
4. Compare the four assemblies at neutral.
5. Apply a left command.
6. Apply a right command.
7. Compare upper and lower views.
8. Close FlightGear after the check.

![Native neutral view: four yellow assemblies follow the wing trailing edges.](../../images/lot80/native/upper-0.jpg)

![Native view with positive command: one side rises and the other lowers.](../../images/lot80/native/upper-1.jpg)

![Illuminated lower view with opposite command; moving assemblies remain distinct from the struts.](../../images/lot80/native/lower-lit--1.jpg)

Captures use FlightGear 2024.1.7 with forced angles and the null flight model.
The glider is inverted to illuminate the underside. This is not a flight trial.
A separate JSBSim session checks the connection from `controls/flight/aileron` to the displayed angles.
Commands −1, 0, +1 and return to 0 give the expected angles.
The [native control report](../../images/lot80/native/controls-native.json) preserves these readings.
This property test does not verify the keyboard or physical input devices.
All FlightGear processes created for these checks are closed.

## Repeat the checks

**Requirements:** project development dependencies, including NumPy, JSBSim and Pillow.

```powershell
python -m tools.aileron_audit --flight --output build/vis78/reponse.json
python -m tools.aileron_clearance --output build/vis78/jeux.json
python -m unittest discover -s tests -p test_ailerons.py
python -m tools.check_workbook build/atelier-alpha18
```

Choose a new folder for the workbook rebuild.
Add the following recipe to the other workshop files. Chapter 2 calls `build_wings` to build the wings.

## Volume recipe

```python
"""FR : Construire les quatre éléments d’aileron d’après J1, J2 et J48.
EN: Build four aileron assemblies using J1, J2 and J48.
"""
from math import ceil

import numpy as np

from tools.airframe_geometry import WING_PROFILE, WING_SECTIONS, wing_mesh_sections, wing_point

INNER, JOINT, OUTER = (value*.0254 for value in (162, 224.75, 296))
# FR : Jeux de maquette, non cotés dans le manuel examiné.
# EN: Model clearances, not dimensioned in the examined manual.
END_GAP = .003
HINGE_DROP = .002
SKIN_GAP = .002
RECESS_SLOPE = .85


def section(y):
    """FR : Interpoler les cotes J1 sans déplacer leurs stations.
    EN: Interpolate J1 dimensions without moving their stations.
    """
    span = abs(y)
    for (a, x, c, z), (b, xx, cc, zz) in zip(WING_SECTIONS, WING_SECTIONS[1:]):
        if a <= span <= b:
            t = (span-a)/(b-a)
            return x+t*(xx-x), c+t*(cc-c), z+t*(zz-z)
    raise ValueError('Station hors aile / Station outside wing')


def basis(side, part):
    """FR : Axe droit sous le bord avant inférieur, comme les détails J49.
    EN: Straight axis below the lower leading edge, as in the J49 details.
    """
    if part not in ('inner', 'outer'):
        raise ValueError('Élément inconnu / Unknown assembly')
    # FR : Les deux éléments partagent un axe droit dans cette approximation.
    # EN: Both assemblies share one straight axis in this approximation.
    a, b = INNER, OUTER
    points = []
    for y in (side*a, side*b):
        x, chord, z = section(y)
        h = -.028+(.002+.028)*(.775-.68)/(1-.68)
        points.append(np.array(wing_point((x+.775*chord, y, z+h*chord))))
    # FR : Orienter les deux axes vers la droite pour conserver le signe des angles.
    # EN: Point both axes to the right to retain the angle convention.
    start, end = sorted(points, key=lambda p: p[1])
    axis = (end-start)/np.linalg.norm(end-start)
    y = side*(a+b)/2
    aft = np.array(wing_point((1, y, 0)))-np.array(wing_point((0, y, 0)))
    aft -= axis*np.dot(aft, axis)
    aft /= np.linalg.norm(aft)
    up = np.cross(aft, axis)
    return start-HINGE_DROP*up, axis, aft, up


def clip(points, distance):
    """FR : Garder le côté négatif d’un plan, avec ses intersections.
    EN: Keep the negative side of a plane, including intersections.
    """
    output = []
    for a, b in zip(points, points[1:]+points[:1]):
        da, db = distance(a), distance(b)
        if da <= 0:
            output.append(a)
        if (da <= 0) != (db <= 0):
            output.append(a+(b-a)*da/(da-db))
    return output


def ring(y, side, frame=None, mobile=False):
    """FR : Couper une section dans le plan du bout et le plan de charnière.
    EN: Cut a section with the end plane and hinge plane.
    """
    points = []
    reference = basis(side, 'inner')
    origin, axis, _, _ = reference
    target = (side*y-origin[1])/axis[1]
    for f, h in WING_PROFILE:
        def point(span):
            x, chord, z = section(span*side)
            return np.array(wing_point((x+chord*f, span*side, z+chord*h)))

        # FR : Bouts perpendiculaires à l’axe : leur jeu ne change pas en rotation.
        # EN: Ends perpendicular to the axis retain their clearance during rotation.
        if INNER-1e-10 <= y <= OUTER+1e-10:
            low, high = y-.12, y+.12
            for _ in range(40):
                middle = (low+high)/2
                if side*(np.dot(point(middle)-origin, axis)-target) < 0:
                    low = middle
                else:
                    high = middle
            points.append(point((low+high)/2))
        else:
            points.append(point(y))
    if frame is None:
        return points
    origin, _, aft, up = frame
    if mobile:
        return clip(points, lambda p: -np.dot(p-origin, aft))
    return clip(points, lambda p: (np.dot(p-origin, aft)
                                  + RECESS_SLOPE*np.dot(p-origin, up)+SKIN_GAP))


def build_wings(poly):
    """FR : Fermer les volumes ; les jeux restent visibles au neutre.
    EN: Close volumes; the clearances remain visible at neutral.
    """
    for side in (-1, 1):
        def emit(name, material, *points):
            poly(name, material, *(reversed(points) if side < 0 else points))

        def connect(name, first, second):
            for i in range(len(first)):
                emit(name, 0, first[i-1], first[i], second[i], second[i-1])

        for a, b, part in ((WING_SECTIONS[0][0], INNER, None),
                           (INNER, JOINT, 'inner'), (JOINT, OUTER, 'outer'),
                           (OUTER, WING_SECTIONS[-1][0], None)):
            frame = basis(side, part) if part else None
            anchors = {a, b} | {row[0] for row in wing_mesh_sections() if a < row[0] < b}
            stations = sorted(anchors)
            rings = [ring(y, side, frame) for y in stations]
            name = f'aile{side}'
            for first, second in zip(rings, rings[1:]):
                connect(name, first, second)
            emit(name, 0, *reversed(rings[0]))
            emit(name, 0, *rings[-1])
            if part:
                count = ceil((b-a)/.2)
                stations = [a+END_GAP+(b-a-2*END_GAP)*i/count for i in range(count+1)]
                rings = [ring(y, side, frame, mobile=True) for y in stations]
                name = f'aileron-{part}{side}'
                for first, second in zip(rings, rings[1:]):
                    connect(name, first, second)
                emit(name, 0, *reversed(rings[0]))
                emit(name, 0, *rings[-1])
```
