"""FR : Vérifier les faces livrées autour du passage de sangle.
EN: Check delivered faces around the strap opening.
"""
import unittest
from pathlib import Path

import numpy as np

from tools.mesh_contact import triangles
from tools.parts_atlas import read_mesh


class HeadProtectorNormalsTests(unittest.TestCase):
    def test_exported_faces_point_toward_pilot_without_zero_area(self):
        root = Path(__file__).resolve().parents[1]
        _, objects = read_mesh(root/'src/SW233/Models/sw233.ac')
        for name in ('dossier-arriere-moule', 'passage-sangle-demi-lune'):
            with self.subTest(part=name):
                faces = triangles(objects[name])
                normals = np.cross(faces[:, 1]-faces[:, 0], faces[:, 2]-faces[:, 0])
                self.assertTrue(np.all(np.linalg.norm(normals, axis=1) > 1e-12))
                self.assertTrue(np.all(normals[:, 0] < 0))
