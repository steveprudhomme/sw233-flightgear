"""FR : Vérifier le nez et les instruments après réduction de largeur.
EN: Check the nose and instruments after the width correction.
"""
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tools.nose_audit import section_width
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


class NoseClearanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.objects = read_mesh(ROOT / 'src/SW233/Models/sw233.ac')

    def test_five_sections_match_scan_with_reading_margin(self):
        # FR : Lectures A1 indépendantes ; marge de huit pixels, pas des cotes.
        # EN: Independent A1 readings; eight-pixel margin, not specified dimensions.
        for x, width in ((.942112, .715153), (.793124, .695288), (.644135, .675422),
                         (.495146, .595961), (.346157, .476769)):
            with self.subTest(station=x):
                lo, hi = section_width(self.objects['fuselage'], x)
                self.assertLess(abs(hi-lo-width), .080)

    def test_instrument_rims_are_inside_panel(self):
        outline = [(p[1], p[2]) for _, face in self.objects['tableau'] for p in face]
        for name in ('alt-bague', 'ias-bague', 'vsi-bague', 'radio-contour',
                     'aerateur-bague'):
            for _, face in self.objects[name]:
                for _, y, z in face:
                    crossings = 0
                    for (a, b), (c, d) in zip(outline, outline[1:]+outline[:1]):
                        if (b > z) != (d > z) and y < a+(z-b)*(c-a)/(d-b):
                            crossings += 1
                    self.assertEqual(crossings % 2, 1, (name, y, z))

    def test_variometer_pivot_matches_dial_centre(self):
        model = ET.parse(ROOT / 'src/SW233/Models/sw233-model.xml')
        pivot = model.find("animation[object-name='vario']/center")
        points = [p for _, face in self.objects['vsi-fond'] for p in face]
        for axis, index in (('y-m', 1), ('z-m', 2)):
            midpoint = (min(p[index] for p in points)+max(p[index] for p in points))/2
            self.assertAlmostEqual(float(pivot.findtext(axis)), midpoint, places=5)
