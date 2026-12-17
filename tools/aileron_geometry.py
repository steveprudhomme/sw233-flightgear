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
