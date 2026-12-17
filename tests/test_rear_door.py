"""FR : Vérifier projection et disposition de la porte droite.
EN: Check projection and right-door layout.
"""
import unittest
from pathlib import Path

from tools.airframe_geometry import right_shell_y, split_door_skin
from tools.parts_atlas import read_mesh


class RearDoorTests(unittest.TestCase):
    def test_cut_preserves_nonplanar_surface_and_partition_area(self):
        # FR : Flanc connu ; le triangle doit couvrir 0,5 × 0,43 / 2.
        # EN: Known side; the triangle must cover 0.5 × 0.43 / 2.
        rings = [[(0, 0, 0), (0, 1, 1)], [(1, 0, 0), (1, 2, 1)]]
        pieces = split_door_skin(rings, (.25, 1.25, 1), (.75, 1.75, 1))[0]
        areas = {'fuselage': 0, 'porte-peau': 0}
        for name, face in pieces:
            area = abs(sum(a[0]*b[2]-b[0]*a[2]
                           for a, b in zip(face, face[1:]+face[:1])))/2
            self.assertGreater(area, 1e-12)
            areas[name] += area
            for x, y, z in face:
                self.assertAlmostEqual(y, right_shell_y(rings, x, z), places=10)
        self.assertAlmostEqual(sum(areas.values()), 1)
        self.assertAlmostEqual(areas['porte-peau'], .5*.430/2)

    def test_separate_panel_is_right_only_and_has_no_duplicate_fixed_face(self):
        root = Path(__file__).resolve().parents[1]
        _, objects = read_mesh(root/'src/SW233/Models/sw233.ac')
        panel = objects['porte-peau']
        self.assertTrue(panel)
        fixed_faces = {tuple(sorted(face)) for _, face in objects['fuselage']}
        for _, face in panel:
            self.assertNotIn(tuple(sorted(face)), fixed_faces)
            self.assertTrue(all(y > 0 and 1.83 < x < 2.50 for x, y, z in face))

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
