import unittest

from tools.manual_overlay import project, similarity


class ManualOverlayTests(unittest.TestCase):
    def test_known_rotation_scale_and_translation(self):
        factor, shift = similarity([(0, 0), (2, 0)], [(3, 4), (3, 10)])
        self.assertAlmostEqual(abs(factor), 3)
        self.assertEqual(project((1, 0, -1), factor, shift), (0, 7))

    def test_preserves_distance_ratio_off_anchor_axis(self):
        factor, shift = similarity([(2, 3), (5, 7)], [(10, 20), (18, 14)])
        a = complex(*project((0, 0, 0), factor, shift))
        b = complex(*project((0, 0, 4), factor, shift))
        self.assertAlmostEqual(abs(b - a), 8)

    def test_rejects_coincident_anchors(self):
        for source, target in [([(0, 0)] * 2, [(0, 0), (1, 0)]), ([(0, 0), (1, 0)], [(0, 0)] * 2)]:
            with self.assertRaises(ValueError):
                similarity(source, target)
