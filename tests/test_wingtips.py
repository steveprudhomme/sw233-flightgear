import unittest
from collections import Counter
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


class WingtipTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.objects = read_mesh(ROOT / "src/SW233/Models/sw233.ac")

    def test_mirrored_components(self):
        for name in ("roue", "ressort", "support", "fixation", "axe", "moyeu"):
            left = self.objects[name + "-roue-aile-1" if name != "roue" else "roue-aile-1"]
            right = self.objects[name + "-roue-aile1" if name != "roue" else "roue-aile1"]
            a = Counter((m, x, -y, z) for m, points in left for x, y, z in points)
            b = Counter((m, x, y, z) for m, points in right for x, y, z in points)
            self.assertEqual(a, b)

    def test_tyre_closed_and_size(self):
        for side in (-1, 1):
            faces = self.objects["roue-aile" + str(side)]
            edges = Counter(
                tuple(sorted((a, b)))
                for _, points in faces
                for a, b in zip(points, points[1:] + points[:1])
            )
            self.assertEqual(set(edges.values()), {2})
            points = [p for _, face in faces for p in face]
            self.assertAlmostEqual(max(p[0] for p in points) - min(p[0] for p in points), 0.09)
            self.assertAlmostEqual(max(p[1] for p in points) - min(p[1] for p in points), 0.03)
            self.assertAlmostEqual(min(p[2] for p in points), 0.505)

    def test_attachment_reaches_wing_skin(self):
        for side in (-1, 1):
            points = [p for _, face in self.objects["fixation-roue-aile" + str(side)] for p in face]
            self.assertLess(min(p[2] for p in points), 0.895)
            self.assertGreater(max(p[2] for p in points), 0.95)
            self.assertLess(max(abs(p[1]) for p in points), 7.7724)
