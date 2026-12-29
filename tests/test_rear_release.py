"""FR : Contrôler les volumes de la commande arrière.
EN: Check rear control volumes.
"""
import unittest
from collections import Counter
from pathlib import Path

import numpy as np

from tools.mesh_contact import triangles
from tools.parts_atlas import read_mesh


class RearReleaseTests(unittest.TestCase):
    def test_closed_outward_volumes_on_left_of_front_backrest(self):
        _, objects = read_mesh(Path(__file__).resolve().parents[1] / 'src/SW233/Models/sw233.ac')
        for name in ('boule', 'tube', 'guide', 'support'):
            faces = objects[name + '-largage-arriere']
            edges = Counter((a, b) for _, face in faces
                            for a, b in zip(face, face[1:] + face[:1]))
            self.assertTrue(all(count == 1 and edges[b, a] == 1
                                for (a, b), count in edges.items()))
            mesh = triangles(faces)
            self.assertTrue(np.all(np.linalg.norm(np.cross(mesh[:, 1]-mesh[:, 0],
                                                           mesh[:, 2]-mesh[:, 0]), axis=1) > 1e-10))
            volume = np.einsum('ij,ij->i', mesh[:, 0],
                               np.cross(mesh[:, 1], mesh[:, 2])).sum() / 6
            self.assertGreater(volume, 0)
            self.assertLess(mesh[:, :, 1].max(), -.25)
            self.assertGreater(mesh[:, :, 2].min(), .09)
            self.assertGreater(mesh[:, :, 0].min(), 1.65)
            self.assertLess(mesh[:, :, 0].max(), 1.85)
