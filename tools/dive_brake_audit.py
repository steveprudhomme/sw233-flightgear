"""FR : Contrôler le dégagement des quatre aérofreins fermés.
EN: Check clearance of the four closed dive brakes.
"""
import argparse
import hashlib
import json
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def triangles(face):
    """FR : Couvrir les deux diagonales possibles des quadrilatères exportés.
    EN: Cover both possible diagonals of exported quadrilaterals.
    """
    for offset in range(2 if len(face) == 4 else 1):
        points = face[offset:]+face[:offset]
        for b, c in zip(points[1:-1], points[2:]):
            yield points[0], b, c


def heights(x, y, faces):
    """FR : Couper les triangles par une verticale dans les axes du modèle.
    EN: Intersect triangles with a vertical line in model axes.
    """
    values = []
    for _, face in faces:
        for a, b, c in triangles(face):
            bx, by, cx, cy = b[0]-a[0], b[1]-a[1], c[0]-a[0], c[1]-a[1]
            determinant = bx*cy-by*cx
            if abs(determinant) < 1e-12:
                continue
            u = ((x-a[0])*cy-(y-a[1])*cx)/determinant
            v = (bx*(y-a[1])-by*(x-a[0]))/determinant
            if u >= -1e-8 and v >= -1e-8 and u+v <= 1+1e-8:
                values.append(a[2]+u*(b[2]-a[2])+v*(c[2]-a[2]))
    return values


def measure(mesh, divisions=16):
    _, objects = read_mesh(mesh)
    rows = []
    for side in (-1, 1):
        for family, sign in (('aerofrein', 1), ('aerofrein-bas', -1)):
            name = family+str(side)
            gaps = []
            for _, face in objects[name]:
                for a, b, c in triangles(face):
                    for i in range(divisions+1):
                        for j in range(divisions+1-i):
                            u, v = i/divisions, j/divisions
                            point = [a[k]+u*(b[k]-a[k])+v*(c[k]-a[k]) for k in range(3)]
                            values = heights(point[0], point[1], objects['aile'+str(side)])
                            if not values:
                                raise ValueError(f'Peau absente / Missing skin: {name}, {point}')
                            surface = max(values) if sign == 1 else min(values)
                            gaps.append(sign*(point[2]-surface))
            rows.append(dict(name=name, samples=len(gaps), minimum_gap_m=min(gaps),
                             maximum_gap_m=max(gaps), penetrating_samples=sum(g < 0 for g in gaps)))
    return dict(mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(), panels=rows,
                method='Vertical gaps; both quad diagonals; sampled, '
                       'not continuous collision proof.',
                limitation='Closed position only; a positive gap is a visual model allowance.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mesh', type=Path, default=ROOT/'src/SW233/Models/sw233.ac')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(measure(args.mesh), indent=2)+'\n', encoding='utf-8')

