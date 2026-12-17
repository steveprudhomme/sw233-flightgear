"""FR : Vérifier les surfaces A2 et la charnière du maillage exporté.
EN: Verify A2 areas and the exported mesh hinge.
"""
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def area(face):
    return abs(sum(a[0]*b[1]-b[0]*a[1]
                   for a, b in zip(face, face[1:]+face[:1]))) / 2


class HorizontalTailTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')

    def test_manual_projected_areas(self):
        for family, square_feet in (('empennage', 11.28), ('profondeur', 9.23)):
            actual = sum(area(face) for side in (-1, 1)
                         for _, face in self.objects[family+str(side)])
            self.assertAlmostEqual(actual, square_feet*.09290304, delta=.00003)

    def test_mirrored_rounded_outline(self):
        for family in ('empennage', 'profondeur'):
            left = {(x, -y, z) for _, f in self.objects[family+'-1'] for x, y, z in f}
            right = {p for _, f in self.objects[family+'1'] for p in f}
            self.assertEqual(left, right)
            self.assertGreater(len(right), 20)
            self.assertEqual({p[2] for p in right}, {.11})

    def test_span_and_hull_length_convention(self):
        # FR : Convention VIS-77B : mesurer depuis la coque, hors poignée.
        # EN: VIS-77B convention: measure from the hull, excluding the handle.
        tail = [p for family in ('empennage', 'profondeur') for side in (-1, 1)
                for _, face in self.objects[family+str(side)] for p in face]
        nose = min(p[0] for _, face in self.objects['fuselage'] for p in face)
        self.assertAlmostEqual(max(p[1] for p in tail)-min(p[1] for p in tail),
                               93*.0254, places=5)
        self.assertAlmostEqual(max(p[0] for p in tail)-nose, 309*.0254, places=5)

    def test_shared_edge_on_animation_axis(self):
        wrapper = ET.parse(ROOT/'src/SW233/Models/sw233-model.xml')
        for side in (-1, 1):
            fixed = {p for _, f in self.objects['empennage'+str(side)] for p in f}
            moving = {p for _, f in self.objects['profondeur'+str(side)] for p in f}
            common = fixed & moving
            self.assertEqual(len(common), 2)
            animation = next(a for a in wrapper.findall('animation')
                             if a.findtext('object-name') == 'profondeur'+str(side))
            cx = float(animation.findtext('center/x-m'))
            cz = float(animation.findtext('center/z-m'))
            self.assertEqual(animation.findtext('axis/y'), '1')
            for x, _, z in common:
                self.assertAlmostEqual(x, cx, delta=.00001)
                self.assertAlmostEqual(z, cz, delta=.00001)
