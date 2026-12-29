"""FR : Vérifier la séparation réelle des volumes exportés.
EN: Check separation of exported volumes."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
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
