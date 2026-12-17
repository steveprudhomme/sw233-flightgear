"""FR : Vérifier les cotes J1, les charnières et les courses A2.
EN: Check J1 dimensions, hinges and A2 travel.
"""
import math
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tools.airframe_geometry import ROOT_X, wing_local
from tools.dive_brake_audit import measure
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def unrotate(p):
    return wing_local(p)


class DiveBrakeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        cls.xml = ET.parse(ROOT/'src/SW233/Models/sw233-model.xml')

    def test_j1_dimensions_and_mirror(self):
        for family, width in (('aerofrein', .1397), ('aerofrein-bas', .1016)):
            left = {p for _, face in self.objects[family+'-1'] for p in face}
            right = {p for _, face in self.objects[family+'1'] for p in face}
            self.assertEqual({(x, -y, z) for x, y, z in left}, right)
            p = [unrotate(v) for v in right]
            self.assertAlmostEqual(min(v[1] for v in p), 1.9177, places=5)
            self.assertAlmostEqual(max(v[1] for v in p), 3.048, places=5)
            self.assertAlmostEqual(max(v[0] for v in p)-min(v[0] for v in p),
                                   width, delta=.00002)

    def test_a2_travel_and_hinge_endpoints(self):
        for family, angle in (('aerofrein', 85), ('aerofrein-bas', 75)):
            for side in (-1, 1):
                name = family+str(side)
                node = next(a for a in self.xml.findall('animation')
                            if a.findtext('type') == 'rotate'
                            and a.findtext('object-name') == name)
                self.assertEqual(float(node.findtext('factor')), angle)
                a = tuple(float(node.findtext('center/'+c+'-m')) for c in 'xyz')
                v = tuple(float(node.findtext('axis/'+c)) for c in 'xyz')
                b = tuple(a[i]-side*v[i] for i in range(3))
                points = {p for _, f in self.objects[name] for p in f}
                for endpoint in (a, b):
                    self.assertLess(min(math.dist(endpoint, p) for p in points), .00001)
                self.assertLess(v[1], 0)

    def test_free_edges_move_outward(self):
        for family, sign in (('aerofrein', 1), ('aerofrein-bas', -1)):
            points = [unrotate(p) for _, f in self.objects[family+'1'] for p in f]
            # FR : Axe vers y négatif : dx positif monte, dx négatif descend.
            # EN: Negative-y axis: positive dx rises, negative dx descends.
            hinge_x = ROOT_X+(29 if sign == 1 else 28.05)*.0254
            free = max(points, key=lambda p: sign*p[0])
            self.assertGreater(sign*(free[0]-hinge_x), .1)


    def test_closed_panels_clear_exported_skin(self):
        # FR : Les deux diagonales de chaque quad sont prises en compte.
        # EN: Both diagonals of each quad are considered.
        report = measure(ROOT/'src/SW233/Models/sw233.ac')
        for panel in report['panels']:
            with self.subTest(panel=panel['name']):
                self.assertEqual(panel['penetrating_samples'], 0)
                self.assertGreater(panel['minimum_gap_m'], .0002)
                self.assertLess(panel['maximum_gap_m'], .002)
