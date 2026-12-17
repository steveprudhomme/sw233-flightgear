"""FR : Contrôler le vrillage exporté depuis les cotes J1.
EN: Check exported twist against J1 dimensions.
"""
import unittest
from pathlib import Path

from tools.wing_angles import measure

ROOT = Path(__file__).resolve().parents[1]


class WingTwistTests(unittest.TestCase):
    def test_j1_relative_washout_and_mirror(self):
        report = measure(ROOT/'src/SW233/Models/sw233.ac')
        # FR : La racine visible est après la station 2 pouces du constructeur.
        # EN: The visible root is beyond the manufacturer 2-inch station.
        root_twist = 1.685*(.44/.0254-2)/(135.5-2)
        expected = (0, 1.685-root_twist, 3-root_twist)
        for wing in report['wings'].values():
            rows = [row for row in wing['sections']
                    if any(abs(row['station_m']-y) < 1e-5 for y in (.44, 3.4417, 7.7724))]
            self.assertEqual(len(rows), 3)
            for row, target in zip(rows, expected):
                difference = rows[0]['chord_angle_model_deg']-row['chord_angle_model_deg']
                self.assertAlmostEqual(difference, target, delta=.002)
        left = report['wings']['aile-1']['sections']
        right = report['wings']['aile1']['sections']
        self.assertEqual([r['chord_angle_model_deg'] for r in left],
                         [r['chord_angle_model_deg'] for r in right])
