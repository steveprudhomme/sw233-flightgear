"""FR : Vérifier la séparation réelle des volumes exportés.
EN: Check separation of exported volumes."""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.crew import finish_crew
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]

class CushionClearance(unittest.TestCase):
    def test_both_occupant_lods_remain_ahead_of_cushions(self):
        _, model = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        faces = model['sieges']
        with TemporaryDirectory() as temp:
            finish_crew(Path(temp))
            _, crew = read_mesh(Path(temp)/'crew.ac')
            for who, split in [('front', 2.0), ('rear', 2.0)]:
                points = [p for _, face in faces for p in face
                          if (p[0] < split) == (who == 'front')]
                front = min(p[0] for p in points)
                for lod in ('fine', 'coarse'):
                    back = max(p[0] for _, face in crew[f'{who}-body-{lod}'] for p in face)
                    self.assertGreater(front-back, .004)
        panel_front = min(p[0] for _, f in model['dossier-arriere-moule'] for p in f)
        rear_edge = max(p[0] for _, f in faces for p in f)
        self.assertLessEqual(rear_edge, panel_front + 1e-5)

    def test_cushions_are_closed_with_outward_faces(self):
        # FR : Chaque arête appartient à deux faces opposées.
        # EN: Each edge belongs to two faces with opposite directions.
        from collections import Counter

        _, model = read_mesh(ROOT / 'src/SW233/Models/sw233.ac')
        for rear in (False, True):
            faces = [face for _, face in model['sieges'] if (face[0][0] > 2) == rear]
            vertices = set(p for face in faces for p in face)
            center = tuple(sum(p[i] for p in vertices) / len(vertices) for i in range(3))
            edges = Counter()
            for face in faces:
                normal = [0.0, 0.0, 0.0]
                for a, b in zip(face, face[1:] + face[:1]):
                    edges[(a, b)] += 1
                    normal[0] += (a[1] - b[1]) * (a[2] + b[2])
                    normal[1] += (a[2] - b[2]) * (a[0] + b[0])
                    normal[2] += (a[0] - b[0]) * (a[1] + b[1])
                outward = [sum(p[i] for p in face) / len(face) - center[i] for i in range(3)]
                self.assertGreater(sum(normal[i] * outward[i] for i in range(3)), 1e-10)
            for (a, b), count in edges.items():
                self.assertEqual(count, 1)
                self.assertEqual(edges[(b, a)], 1)
