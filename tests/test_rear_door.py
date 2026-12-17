"""FR : Vérifier projection et disposition de la porte droite.
EN: Check projection and right-door layout.
"""
import unittest
from pathlib import Path

from tools.airframe_geometry import right_shell_y
from tools.parts_atlas import read_mesh


class RearDoorTests(unittest.TestCase):
    def test_projection_uses_each_triangle_of_nonplanar_face(self):
        # FR : Quadrilatère non plan ; y vaut x+z sur le premier triangle.
        # EN: Non-planar quad; y equals x+z on the first triangle.
        rings = [[(0, 0, 0), (0, 1, 1)], [(1, 0, 0), (1, 2, 1)]]
        self.assertAlmostEqual(right_shell_y(rings, .25, .75), 1.0)
        self.assertAlmostEqual(right_shell_y(rings, .75, .25), .5)
        with self.assertRaises(ValueError):
            right_shell_y(rings, .5, 1.1)

    def test_right_triangle_and_no_left_fuselage_door(self):
        root = Path(__file__).resolve().parents[1]
        _, objects = read_mesh(root/'src/SW233/Models/sw233.ac')
        self.assertNotIn('contour-porte-1', objects)
        self.assertIn('vitrage-gauche', objects)
        points = [p for _, face in objects['contour-porte1'] for p in face]
        self.assertTrue(all(p[1] > 0 for p in points))
        # FR : Le bas doit converger vers l'avant, pas former un plancher en U.
        # EN: The bottom must converge forward, not form a U-shaped floor.
        bottom = min(p[2] for p in points)
        near_tip = [p for p in points if p[2] < bottom + .015]
        self.assertLess(max(p[0] for p in near_tip)-min(p[0] for p in near_tip), .04)
        self.assertLess(max(p[0] for p in near_tip), 1.88)
        self.assertGreater(bottom, -.23)
