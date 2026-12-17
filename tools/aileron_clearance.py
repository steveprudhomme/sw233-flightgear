"""FR : Mesurer l’enveloppe et les jeux des ailerons exportés.
EN: Measure the envelope and clearances of exported ailerons.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from tools.aileron_geometry import INNER, JOINT, OUTER, RECESS_SLOPE, SKIN_GAP, basis
from tools.airframe_geometry import wing_local
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def convex_outline(points):
    """FR : Entourer la projection de tous les sommets, sans mesurer le scan.
    EN: Enclose the projection of all vertices, without measuring the scan.
    """
    points = sorted(set(points))

    def cross(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])

    lower, upper = [], []
    for group, sequence in ((lower, points), (upper, reversed(points))):
        for p in sequence:
            while len(group) > 1 and cross(group[-2], group[-1], p) <= 0:
                group.pop()
            group.append(p)
    return lower[:-1]+upper[:-1]


def audit():
    """FR : Échantillonner les rotations par pas de 1°, dans le repère de l’axe.
    EN: Sample rotations in 1-degree steps, in the hinge frame.
    """
    mesh = ROOT/'src/SW233/Models/sw233.ac'
    _, objects = read_mesh(mesh)
    rows = []
    for side in (-1, 1):
        for part, (lo, hi) in zip(('inner', 'outer'), ((INNER, JOINT), (JOINT, OUTER))):
            name = f'aileron-{part}{side}'
            points = np.array(list({p for _, f in objects[name] for p in f}))
            outline = convex_outline([wing_local(p)[:2] for p in points])
            area = abs(sum(a[0]*b[1]-b[0]*a[1]
                           for a, b in zip(outline, outline[1:]+outline[:1])))/2
            origin, axis, aft, up = basis(side, part)
            minimum, end_min = math.inf, math.inf
            for degree in range(-38, 19):
                theta = math.radians(degree)
                relative = points-origin
                moved = (relative*math.cos(theta)+np.cross(axis, relative)*math.sin(theta)
                         + np.outer(relative@axis, axis)*(1-math.cos(theta))+origin)
                gaps = ((moved-origin)@aft+RECESS_SLOPE*((moved-origin)@up)+SKIN_GAP)
                minimum = min(minimum, float(gaps.min())/math.sqrt(1+RECESS_SLOPE**2))
                low, high = sorted((side*y-origin[1])/axis[1] for y in (lo, hi))
                along = (moved-origin)@axis
                end_min = min(end_min, float(along.min())-low, high-float(along.max()))
            rows.append(dict(object=name, local_convex_plan_envelope_m2=area,
                             min_recess_plane_distance_m=minimum,
                             min_end_plane_distance_m=end_min))
    return dict(
        version=(ROOT/'VERSION').read_text().strip(),
        mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
        scope='Exported vertices sampled every degree from -38 to +18; local unrigged '
              'convex plan envelopes, not manufacturer measurements',
        rows=rows, total_area_m2=sum(r['local_convex_plan_envelope_m2'] for r in rows))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    report = audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    print(args.output)
