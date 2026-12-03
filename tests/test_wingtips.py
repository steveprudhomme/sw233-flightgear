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
            cx = (max(p[0] for p in points)+min(p[0] for p in points))/2
            cz = (max(p[2] for p in points)+min(p[2] for p in points))/2
            radius = max(((p[0]-cx)**2+(p[2]-cz)**2)**.5 for p in points)
            self.assertAlmostEqual(radius, .045, delta=0.00001)
            self.assertAlmostEqual(max(p[1] for p in points) - min(p[1] for p in points), 0.03)

    def test_attachment_reaches_wing_skin(self):
        for side in (-1, 1):
            points = [p for _, face in self.objects["fixation-roue-aile" + str(side)] for p in face]
            # FR : Le support doit traverser la peau exportÃ©e Ã  sa position rÃ©elle.
            # EN: The attachment must cross the exported skin at its actual position.
            x = (min(p[0] for p in points)+max(p[0] for p in points))/2
            y = sum((min(p[1] for p in points),max(p[1] for p in points)))/2
            heights = []
            for _,face in self.objects['aile'+str(side)]:
                for i in range(1,len(face)-1):
                    a,b,c = face[0],face[i],face[i+1]
                    det = (b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
                    if abs(det)<1e-10:
                        continue
                    u = ((b[1]-c[1])*(x-c[0])+(c[0]-b[0])*(y-c[1]))/det
                    v = ((c[1]-a[1])*(x-c[0])+(a[0]-c[0])*(y-c[1]))/det
                    if min(u,v,1-u-v)>=-1e-5:
                        heights.append(u*a[2]+v*b[2]+(1-u-v)*c[2])
            self.assertTrue(heights)
            self.assertLess(min(p[2] for p in points),max(heights))
            self.assertGreater(max(p[2] for p in points),min(heights))
            self.assertLess(max(abs(p[1]) for p in points), 7.7724)
