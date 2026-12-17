"""FR : Cas gÃ©omÃ©triques connus, indÃ©pendants du planeur.
EN: Known geometry cases, independent of the glider.
"""
import unittest
from pathlib import Path

import numpy as np

from tools.mesh_contact import Solid, crossing, triangles


def cube(offset=0):
    points = np.array([(x+offset, y, z) for x, y, z in
                       ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0),
                        (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))])
    faces = ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4),
             (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))
    return triangles([(0, points[list(face)]) for face in faces])


class ContactTests(unittest.TestCase):
    def test_inside_diagonal(self):
        self.assertEqual(Solid(cube()).classify((.5, .5, .5)), 'inside')

    def test_inside_off_diagonal(self):
        self.assertEqual(Solid(cube()).classify((.2, .3, .4)), 'inside')

    def test_outside_before(self):
        self.assertEqual(Solid(cube()).classify((-.1, .5, .5)), 'outside')

    def test_outside_after(self):
        self.assertEqual(Solid(cube()).classify((1.1, .5, .5)), 'outside')

    def test_boundary_face(self):
        self.assertEqual(Solid(cube()).classify((0, .5, .5)), 'boundary')

    def test_boundary_corner(self):
        self.assertEqual(Solid(cube()).classify((1, 1, 1)), 'boundary')

    def test_adjacent_caps_cancel(self):
        solid = Solid(np.concatenate((cube(), cube(1))))
        assert solid.classify((.5, .5, .5)) == 'inside'
        assert solid.classify((1.5, .5, .5)) == 'inside'


    def test_proper_crossing_is_symmetric(self):
        first = np.array(((0., 0, 0), (2, 0, 0), (0, 2, 0)))
        second = np.array(((.5, .5, -1), (.5, .5, 1), (2, 2, 1)))
        for a, b in ((first, second), (second, first)):
            hit = crossing(a, b)
            assert hit is not None
            assert abs(hit[2]) < 1e-10


    def test_separate_and_coplanar_are_not_proper_crossings(self):
        first = np.array(((0., 0, 0), (2, 0, 0), (0, 2, 0)))
        assert crossing(first, first+np.array((0, 0, 1))) is None
        assert crossing(first, first) is None

    def test_exported_canopy_clears_wings_at_sampled_positions(self):
        from tools.canopy_contact import audit

        root = Path(__file__).resolve().parents[1]
        report = audit(root/'src/SW233/Models/sw233.ac',
                       root/'src/SW233/Models/sw233-model.xml', check_faces=True)
        self.assertEqual(len(report['rows']), 137)
        for row in report['rows']:
            with self.subTest(percent=row['percent']):
                self.assertEqual(row['hits'], [])
                self.assertEqual(row['proper_face_crossings'], [])
