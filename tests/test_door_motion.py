"""FR : Vérifier la rotation rigide et les pièces liées à la commande.
EN: Check rigid rotation and parts linked to the control.
"""
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

from tools.door_motion import AXIS, CENTER, rotate

ROOT = Path(__file__).resolve().parents[1]


class DoorMotionTests(unittest.TestCase):
    def test_rigid_rotation_preserves_axis_and_distances(self):
        center, axis = np.array(CENTER), np.array(AXIS)
        points = np.array([center, center+axis, center+(.5, 0, 0), center+(.2, -.1, .3)])
        moved = rotate(points, 90)
        np.testing.assert_allclose(moved[:2], points[:2], atol=1e-12)
        np.testing.assert_allclose(np.linalg.norm(moved-center, axis=1),
                                   np.linalg.norm(points-center, axis=1), atol=1e-12)
        np.testing.assert_allclose(rotate(moved, -90), points, atol=1e-12)
        self.assertGreater(moved[2, 1], points[2, 1]+.49)

    def test_xml_moves_complete_door_and_keeps_roof_fixed(self):
        model = ET.parse(ROOT/'src/SW233/Models/sw233-model.xml')
        motion = next(a for a in model.findall('animation')
                      if a.findtext('property') == '/sim/sw233/door/position')
        self.assertEqual(tuple(float(motion.findtext(f'center/{a}-m')) for a in 'xyz'), CENTER)
        self.assertEqual(tuple(float(motion.findtext(f'axis/{a}')) for a in 'xyz'), AXIS)
        self.assertEqual(float(motion.findtext('factor')), 90)
        self.assertEqual({n.text for n in motion.findall('object-name')},
                         {'porte-peau', 'vitrage-droit', 'contour-porte1', 'cadre-porte',
                          'doublure-porte', 'vis-porte', 'charnieres-porte-mobiles',
                          'poignee-porte'})
        dialog = ET.parse(ROOT/'src/SW233/gui/dialogs/door.xml')
        self.assertEqual({n.text for n in dialog.findall('.//binding/script')},
                         {'sw233_door.request(1);', 'sw233_door.request(0);', 'sw233_door.stop();'})
