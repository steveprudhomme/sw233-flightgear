"""FR : Rechercher les sommets mobiles qui entrent dans les ailes exportées.
EN: Find moving vertices that enter the exported wings.
"""
import argparse
import hashlib
import json
import math
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

from tools.mesh_contact import Solid, crossing, triangles
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def audit(mesh, animation, check_faces=False):
    """FR : Échantillonner la rotation XML ; conserver les témoins de chaque pièce.
    EN: Sample the XML rotation; retain witnesses for each part.
    """
    _, objects = read_mesh(mesh)
    motion = next(item for item in ET.parse(animation).findall('animation')
                  if item.findtext('property') == '/sim/sw233/canopy/position')
    center = np.array([float(motion.findtext(f'center/{axis}-m')) for axis in 'xyz'])
    axis = np.array([float(motion.findtext(f'axis/{axis}')) for axis in 'xyz'])
    axis /= np.linalg.norm(axis)
    factor = float(motion.findtext('factor'))
    names = [item.text for item in motion.findall('object-name')]
    moving = {name: np.array(sorted({p for _, face in objects[name] for p in face}))
              for name in names}
    surfaces = {name: triangles(objects[name]) for name in names}
    wings = {name: Solid(triangles(objects[name])) for name in ('aile-1', 'aile1')}
    # FR : Pas plus fin près de la fermeture ; ceci n'est pas un contrôle continu.
    # EN: Finer steps near closure; this is not a continuous collision check.
    positions = sorted(set(np.arange(0, 12.01, .25).tolist()+list(range(13, 101))))
    rows = []
    for percent in positions:
        angle = math.radians(factor*percent/100)
        hits = []
        for name, points in moving.items():
            relative = points-center
            rotated = (relative*math.cos(angle)+np.cross(axis, relative)*math.sin(angle)
                       +np.outer(relative@axis, axis)*(1-math.cos(angle))+center)
            for wing, solid in wings.items():
                candidates = rotated[np.all(rotated >= solid.low-solid.tolerance, axis=1)
                                     & np.all(rotated <= solid.high+solid.tolerance, axis=1)]
                groups = {}
                for point in candidates:
                    state = solid.classify(point)
                    if state != 'outside':
                        groups.setdefault(state, []).append(point.tolist())
                for state, points in groups.items():
                    hits.append(dict(part=name, wing=wing, state=state,
                                     count=len(points), witness=points[0]))
        face_hits = []
        if check_faces:
            for name, surface in surfaces.items():
                relative = surface-center
                rotated = (relative*math.cos(angle)+np.cross(axis, relative)*math.sin(angle)
                           +np.expand_dims(relative@axis, -1)*axis*(1-math.cos(angle))+center)
                for wing, solid in wings.items():
                    lows, highs = solid.mesh.min(axis=1), solid.mesh.max(axis=1)
                    for index, triangle in enumerate(rotated):
                        candidates = np.flatnonzero(
                            np.all(highs >= triangle.min(axis=0), axis=1)
                            & np.all(lows <= triangle.max(axis=0), axis=1))
                        for target in candidates:
                            witness = crossing(triangle, solid.mesh[target], solid.tolerance)
                            if witness is not None:
                                face_hits.append(dict(part=name, wing=wing, face=index,
                                                      wing_face=int(target),
                                                      witness=witness.tolist()))
                                break
        rows.append(dict(percent=percent, hits=hits, proper_face_crossings=face_hits))
    return dict(mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
                animation_sha256=hashlib.sha256(animation.read_bytes()).hexdigest(),
                tolerance_m=2e-5, method='three-axis vertex classification',
                faces_checked=check_faces,
                limitation='Discrete poses; coplanar faces and continuous sweep not certified.',
                rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--faces', action='store_true')
    parser.add_argument('--mesh', type=Path, default=ROOT/'src/SW233/Models/sw233.ac')
    parser.add_argument('--animation', type=Path,
                        default=ROOT/'src/SW233/Models/sw233-model.xml')
    args = parser.parse_args()
    report = audit(args.mesh, args.animation, args.faces)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    contacts = [row for row in report['rows']
                if any(hit['state'] == 'inside' for hit in row['hits'])]
    print(f"Positions avec pénétration / Positions with penetration: {len(contacts)}")


if __name__ == '__main__':
    main()
