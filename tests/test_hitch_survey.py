"""FR : Vérifier les intersections utilisées pour mesurer le vide sous la coque.
EN: Check the intersections used to measure the gap below the shell.
"""
import unittest

from tools.hitch_survey import vertical_hits


class HitchSurveyTests(unittest.TestCase):
    def test_sloped_shell_and_upper_surface(self):
        faces = [(0, [(0, 0, 0), (1, 0, -1), (0, 1, 0)]),
                 (0, [(0, 0, 2), (1, 0, 2), (0, 1, 2)])]
        self.assertEqual(vertical_hits(faces, .25, .25), [-.25, 2])

    def test_shared_edge_and_degenerate_face(self):
        faces = [(0, [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]),
                 (0, [(0, 0, 0), (0, 0, 1), (0, 0, 2)])]
        self.assertEqual(vertical_hits(faces, .5, .5), [0])
        with self.assertRaises(ValueError):
            vertical_hits(faces, 2, 2)
