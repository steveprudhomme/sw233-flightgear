"""FR : Vérifier les faces livrées autour du passage de sangle.
EN: Check delivered faces around the strap opening.
"""
import unittest
import xml.etree.ElementTree as ET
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

    def test_panel_material_is_local_and_does_not_emit_light(self):
        root = Path(__file__).resolve().parents[1]
        model = ET.parse(root/'src/SW233/Models/sw233-model.xml').getroot()
        materials = [a for a in model.findall('animation')
                     if a.findtext('type') == 'material'
                     and a.findtext('object-name') == 'dossier-arriere-moule']
        self.assertEqual(len(materials), 1)
        material = materials[0]
        self.assertEqual(len(material.findall('object-name')), 1)
        for channel in ('red', 'green', 'blue'):
            self.assertEqual(float(material.findtext('emission/'+channel)), 0)
            self.assertGreater(float(material.findtext('diffuse/'+channel)), 0)
            self.assertLess(float(material.findtext('diffuse/'+channel)), 1)
