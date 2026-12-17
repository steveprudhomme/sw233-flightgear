"""FR : Tester un axe de porte estimé sur le maillage exporté.
EN: Test an estimated door axis on the exported mesh.
"""
import argparse
import hashlib
import json
from pathlib import Path

import numpy as np

from tools.mesh_contact import Solid, crossing, triangles
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]
# FR : Points du modèle, relevés au seuil et à la pointe ; aucune cote constructeur.
# EN: Model points at sill and tip; these are not manufacturer dimensions.
# FR : Axe déporté de 15 mm vers l’extérieur, estimation du barillet.
# EN: Axis offset 15 mm outward, an estimated hinge-barrel position.
CENTER = (1.84, .455, .22599)
AXIS = (0, -.02551, .430)


def rotate(points, degrees, center=CENTER, axis=AXIS):
    """FR : Rotation rigide ; angle positif vers l'extérieur droit.
    EN: Rigid rotation; positive angle moves outward on the right.
    """
    points, center, axis = np.asarray(points), np.asarray(center), np.asarray(axis)
    axis = axis / np.linalg.norm(axis)
    angle = np.deg2rad(degrees)
    relative = points-center
    return (relative*np.cos(angle)+np.cross(axis, relative)*np.sin(angle)
            +np.expand_dims(relative@axis, -1)*axis*(1-np.cos(angle))+center)


def audit(mesh, step=5, canopy_degrees=0):
    """FR : Chercher traversées de faces et sommets intérieurs aux ailes.
    EN: Find face crossings and vertices inside wings.
    """
    _, objects = read_mesh(mesh)
    moving_names = ('porte-peau', 'vitrage-droit', 'contour-porte1',
                    'cadre-porte', 'doublure-porte', 'vis-porte',
                    'charnieres-porte-mobiles', 'poignee-porte')
    obstacle_names = ('aile1', 'aile-1', 'hauban1', 'dossier-arriere-moule',
                      'sieges', 'pare-brise', 'cadre-mobile', 'arceaux',
                      'habillage-racine1', 'longerons-verriere', 'joint-mobile',
                      'vis-mobiles', 'poignee-verriere', 'fuselage',
                      'raccord-vitre-droit', 'charnieres-porte-fixes')
    moving = {name: triangles(objects[name]) for name in moving_names}
    fixed = {name: triangles(objects[name]) for name in obstacle_names}
    # FR : Même axe que le XML de verrière. EN: Same axis as canopy XML.
    for name in ('pare-brise', 'cadre-mobile', 'joint-mobile', 'vis-mobiles', 'poignee-verriere'):
        fixed[name] = rotate(fixed[name], canopy_degrees, (.95, -.335, .28), (.89, -.105, -.06))
    bounds = {name: (faces.min(axis=1), faces.max(axis=1)) for name, faces in fixed.items()}
    wings = {name: Solid(fixed[name]) for name in ('aile1', 'aile-1')}
    rows = []
    for degrees in sorted(set(range(0, 91, step)) | {90}):
        contacts = []
        minimum_y = float('inf')
        for name, faces in moving.items():
            moved = rotate(faces, degrees)
            minimum_y = min(minimum_y, float(moved[:, :, 1].min()))
            for obstacle, surface in fixed.items():
                low, high = bounds[obstacle]
                count, witness = 0, None
                for triangle in moved:
                    candidates = np.flatnonzero(np.all(high >= triangle.min(axis=0), axis=1)
                                                & np.all(low <= triangle.max(axis=0), axis=1))
                    for index in candidates:
                        hit = crossing(triangle, surface[index])
                        if hit is not None:
                            count += 1
                            witness = hit.tolist()
                            break
                if count:
                    contacts.append(dict(part=name, obstacle=obstacle,
                                         state='face-crossing', count=count, witness=witness))
            for obstacle, solid in wings.items():
                points = np.unique(moved.reshape(-1, 3), axis=0)
                inside = [p.tolist() for p in points if solid.classify(p) == 'inside']
                if inside:
                    contacts.append(dict(part=name, obstacle=obstacle, state='inside',
                                         count=len(inside), witness=inside[0]))
        rows.append(dict(angle_deg=degrees, contacts=contacts, minimum_right_y_m=minimum_y))
    return dict(mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(), center=CENTER,
                axis=AXIS, step_deg=step, canopy_degrees=canopy_degrees,
                trial_maximum_deg=90, rows=rows,
                moving=moving_names, obstacles=obstacle_names, tolerance_m=2e-5,
                limitations=['Estimated axis and trial travel, not manufacturer dimensions.',
                             'Discrete poses; coplanar contact and continuous sweep not certified.',
                             'Occupant clearance requires their separate exported mesh.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    parser.add_argument('--mesh', type=Path, default=ROOT/'src/SW233/Models/sw233.ac')
    parser.add_argument('--step', type=int, choices=range(1, 16), default=5)
    parser.add_argument('--canopy-degrees', type=float, default=0)
    args = parser.parse_args()
    result = audit(args.mesh, args.step, args.canopy_degrees)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8')
    print('Poses with contacts / Positions avec contacts:',
          sum(bool(row['contacts']) for row in result['rows']))
