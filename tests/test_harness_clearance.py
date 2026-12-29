"""FR : Vérifier les sangles contre les triangles réels des vêtements.
EN: Check straps against actual clothing triangles.
"""
import unittest

import numpy as np

from tools.crew import build_crew_mesh


def front_at(mesh, y, z):
    """FR : Croiser une droite longitudinale avec les faces exportables.
    EN: Intersect a longitudinal line with exportable faces.
    """
    a, b, c = mesh[:, 0], mesh[:, 1], mesh[:, 2]
    e, f = b-a, c-a
    det = e[:, 1]*f[:, 2]-e[:, 2]*f[:, 1]
    valid = abs(det) > 1e-12
    a, e, f, det = a[valid], e[valid], f[valid], det[valid]
    dy, dz = y-a[:, 1], z-a[:, 2]
    u = (dy*f[:, 2]-dz*f[:, 1])/det
    v = (e[:, 1]*dz-e[:, 2]*dy)/det
    hit = (u >= -1e-8) & (v >= -1e-8) & (u+v <= 1+1e-8)
    values = (a[:, 0]+u*e[:, 0]+v*f[:, 0])[hit]
    return float(values.min()) if len(values) else None


def margins(low_detail=False):
    mesh = build_crew_mesh(low_detail)
    results = {}
    for person in ('front', 'rear'):
        clothing = [p for p in mesh.parts if p[0].startswith(person+'-')
                    and (p[0].endswith(('-torso', '-pelvis', '-nametape'))
                         or '-pocket-' in p[0])]
        triangles = np.array([[p[2][i] for i in f] for p in clothing for f in p[3]])
        for part in mesh.parts:
            if not part[0].startswith(person+'-') or '-shoulder-harness-' not in part[0]:
                continue
            points = list(part[2])
            points += [tuple(sum(part[2][i][j] for i in f)/3 for j in range(3))
                       for f in part[3]]
            clearances = []
            for x, y, z in points:
                front = front_at(triangles, y, z)
                if front is None:
                    raise AssertionError('No clothing surface behind strap sample')
                clearances.append(front-x)
            results[part[0]] = min(clearances)
    return results


class HarnessClearanceTests(unittest.TestCase):
    def test_strap_samples_stay_in_front_of_clothing_at_both_lods(self):
        for low in (False, True):
            values = margins(low)
            self.assertTrue(values)
            for name, margin in values.items():
                with self.subTest(low_detail=low, part=name):
                    self.assertGreater(margin, 0.0001)
    def test_exported_webbing_is_closed_outward_and_nondegenerate(self):
        # FR : Contrôler les fichiers réellement exportés, après arrondi AC3D.
        # EN: Check actual exported files after AC3D rounding.
        from collections import Counter
        from pathlib import Path
        from tempfile import TemporaryDirectory

        from tools.parts_atlas import read_mesh

        for low in (False, True):
            with TemporaryDirectory() as folder:
                path = Path(folder) / 'webbing.ac'
                build_crew_mesh(low).save(path)
                _, objects = read_mesh(path)
                straps = {name: faces for name, faces in objects.items()
                          if 'shoulder-harness' in name or name.endswith('lap-harness')}
                self.assertEqual(len(straps), 8)
                for name, faces in straps.items():
                    with self.subTest(low_detail=low, part=name):
                        directed = Counter()
                        volume = 0.0
                        for _, face in faces:
                            a, b, c = np.array(face)
                            self.assertGreater(np.linalg.norm(np.cross(b-a, c-a)), 1e-12)
                            volume += np.dot(a, np.cross(b, c)) / 6
                            for u, v in zip(face, face[1:]+face[:1]):
                                directed[(tuple(u), tuple(v))] += 1
                        for (u, v), count in directed.items():
                            self.assertEqual(count, 1)
                            self.assertEqual(directed[(v, u)], 1)
                        self.assertGreater(volume, 0)
