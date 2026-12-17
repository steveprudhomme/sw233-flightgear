"""FR : Vérifier les volumes exportés, leurs axes et les courses A2.
EN: Check exported volumes, axes and A2 travel.
"""
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from math import cos, radians, sin
from pathlib import Path

import numpy as np

from tools.aileron_geometry import INNER, JOINT, OUTER, RECESS_SLOPE, SKIN_GAP, basis
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


class AileronGeometryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        cls.xml = ET.parse(ROOT/'src/SW233/Models/sw233-model.xml').getroot()

    def test_four_closed_volumes_and_mirror(self):
        names = {f'aileron-{part}{side}' for side in (-1, 1) for part in ('inner', 'outer')}
        self.assertEqual({n for n in self.objects if n.startswith('aileron')}, names)
        for name in names:
            edges = Counter()
            for _, face in self.objects[name]:
                for a, b in zip(face, face[1:]+face[:1]):
                    edges[tuple(sorted((a, b)))] += 1
            self.assertEqual(set(edges.values()), {2}, name)
        for part in ('inner', 'outer'):
            left = {p for _, face in self.objects[f'aileron-{part}-1'] for p in face}
            right = {p for _, face in self.objects[f'aileron-{part}1'] for p in face}
            self.assertEqual({(x, -y, z) for x, y, z in left}, right)

    def test_projected_area_retains_manual_size_with_documented_gaps(self):
        from tools.aileron_clearance import audit
        report = audit()
        # FR : Les jeux réduisent la surface ; limite de maquette, pas tolérance d’usine.
        # EN: Gaps reduce area; this is a model limit, not a factory tolerance.
        self.assertAlmostEqual(report['total_area_m2'], 18.24*.09290304, delta=.01)
        self.assertTrue(all(row['min_recess_plane_distance_m'] > .0015
                            for row in report['rows']))

    def test_exported_motion_clears_recess_and_span_ends(self):
        for side in (-1, 1):
            for part, (low, high) in zip(('inner', 'outer'), ((INNER, JOINT), (JOINT, OUTER))):
                name = f'aileron-{part}{side}'
                original = np.array(list({p for _, f in self.objects[name] for p in f}))
                animation = next(a for a in self.xml.findall('animation')
                                 if a.findtext('type') == 'rotate'
                                 and a.findtext('object-name') == name)
                center = np.array([float(animation.findtext(f'center/{k}-m')) for k in 'xyz'])
                axis = np.array([float(animation.findtext(f'axis/{k}')) for k in 'xyz'])
                origin, expected_axis, aft, up = basis(side, part)
                np.testing.assert_allclose(center, origin, atol=1e-10)
                np.testing.assert_allclose(axis, expected_axis, atol=1e-10)
                self.assertAlmostEqual(float(animation.findtext('factor')), 180/np.pi)
                hand = 'left' if side < 0 else 'right'
                self.assertEqual(animation.findtext('property'),
                                 f'fdm/jsbsim/fcs/{hand}-aileron-pos-rad')
                relative = original-center
                for degrees in range(-38, 19):
                    angle = radians(degrees)
                    moved = (relative*cos(angle)+np.cross(axis, relative)*sin(angle)
                             + np.outer(relative@axis, axis)*(1-cos(angle))+center)
                    # FR : Le plan coupe toute la peau fixe de cette portion.
                    # EN: This plane bounds all fixed skin in this segment.
                    clearance = (moved-origin)@aft+RECESS_SLOPE*((moved-origin)@up)+SKIN_GAP
                    self.assertGreater(float(clearance.min()), 0, (name, degrees))
                    ends = sorted((side*y-origin[1])/axis[1] for y in (low, high))
                    along = (moved-origin)@axis
                    self.assertGreater(float(along.min()), ends[0], (name, degrees))
                    self.assertLess(float(along.max()), ends[1], (name, degrees))


if __name__ == '__main__':
    unittest.main()
