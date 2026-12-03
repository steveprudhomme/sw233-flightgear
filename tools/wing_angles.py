"""FR : Mesurer les angles exportés. EN: Measure exported wing angles."""
import argparse
import hashlib
import json
from math import atan2, degrees, hypot
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def measure(path):
    """FR : Lire les sommets réels sans réutiliser les paramètres du générateur.
    EN: Read actual vertices without reusing generator parameters.
    """
    _, objects = read_mesh(path)
    wings = {}
    for name in ('aile1', 'aile-1'):
        stations = {}
        for _, face in objects[name]:
            for point in face:
                stations.setdefault(abs(point[1]), set()).add(point)
        rows = []
        for station, points in sorted(stations.items()):
            # FR : Le profil actuel a un seul sommet à chaque extrémité de corde.
            # EN: The current section has one vertex at each chord endpoint.
            le, te = min(points), max(points)
            dx, dz = te[0]-le[0], te[2]-le[2]
            rows.append({'station_m': station, 'leading_edge': le,
                         'trailing_edge': te, 'chord_m': hypot(dx, dz),
                         'chord_angle_model_deg': degrees(atan2(-dz, dx)),
                         'chord_30_percent': [le[i]+.3*(te[i]-le[i]) for i in range(3)]})
        slopes = []
        for a, b in zip(rows, rows[1:]):
            slopes.append(degrees(atan2(b['chord_30_percent'][2]-a['chord_30_percent'][2],
                                       b['station_m']-a['station_m'])))
        wings[name] = {'sections': rows, 'spar_proxy_slopes_deg': slopes,
                       'tip_washout_deg': (rows[0]['chord_angle_model_deg']
                                           - rows[-1]['chord_angle_model_deg'])}
    return {'mesh_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'frame': 'construction: x aft, y right, z up',
            'warning': ('Chord angles are relative to model axes, '
                        'not verified manufacturer incidence. '
                        'The 30% chord line is a spar proxy, not a measured spar.'),
            'j1': {'pdf_page': 236, 'incidence_station_in': [2, 135.5, 306],
                   'incidence_deg': [4, 2.315, 1], 'washout_deg': [0, 1.685, 3],
                   'dihedral_deg': 1.5, 'section': 'NACA 43012A'},
            'wings': wings}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mesh', type=Path, default=ROOT/'src/SW233/Models/sw233.ac')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(measure(args.mesh), indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    main()
