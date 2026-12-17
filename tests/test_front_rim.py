"""FR : Vérifier le raccord partagé et le repère graphique E15 du bord avant.
EN: Check the shared junction and the E15 graphic landmark at the front rim.
"""
import unittest
from pathlib import Path

from tools.manual_overlay import similarity
from tools.parts_atlas import read_mesh


class FrontRimTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root = Path(__file__).resolve().parents[1]
        _, objects = read_mesh(root/'src/SW233/Models/sw233.ac')
        glass = {p for _, face in objects['pare-brise'] for p in face}
        body = {p for _, face in objects['fuselage'] for p in face}
        cls.junction = {p for p in glass & body if p[0] < 1.1 and p[2] >= .28-1e-5}

    def test_nose_and_glass_share_complete_front_arc(self):
        self.assertEqual(len(self.junction), 33)
        self.assertGreater(max(p[1] for p in self.junction), .33)
        self.assertLess(min(p[1] for p in self.junction), -.33)

    def test_front_crown_matches_e15_graphic_landmark(self):
        # FR : Point du dessin, non coté ; marge de lecture de huit pixels.
        # EN: Undimensioned drawing point; eight-pixel reading margin.
        factor, shift = similarity([(.95, -.28), (1.84, -.22599)],
                                   [(280, 1468), (973, 1468)])
        x, _, z = max(self.junction, key=lambda point: point[2])
        projected = complex(x, -z)*factor+shift
        self.assertLess(abs(projected-complex(257, 1354)), 8)
