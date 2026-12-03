"""Regressions for the central glazing junction and rear trim."""
import unittest
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


class RootJunctionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.palette, cls.objects = read_mesh(ROOT / 'src/SW233/Models/sw233.ac')

    def points(self, name):
        return [p for _, face in self.objects[name] for p in face]

    def test_glass_touches_actual_wing_root_profile(self):
        # Extract upper root segments from the exported wing, independent of its generator.
        # FR : Tester l'enveloppe supérieure réelle, même avec une aile inclinée.
        # EN: Test the actual upper envelope, including an inclined wing.
        segments = []
        for _, face in self.objects['aile1']:
            for a, b in zip(face, face[1:] + face[:1]):
                if abs(a[1]-.44)<1e-5 and abs(b[1]-.44)<1e-5 and abs(a[0]-b[0])>1e-5:
                    segments.append((a,b))
        edge = [p for p in self.points('verriere') if abs(p[1] - .44) < 1e-5
                and 1.99 <= p[0] <= 3.16]
        self.assertGreater(len(edge), 20)
        for x, y, z in edge:
            heights = [a[2]+(b[2]-a[2])*(x-a[0])/(b[0]-a[0]) for a,b in segments
                       if min(a[0],b[0])-1e-5 <= x <= max(a[0],b[0])+1e-5]
            self.assertTrue(heights, 'Glazing edge outside actual root segments')
            self.assertAlmostEqual(z,max(heights),places=4)

    def test_grey_caps_and_left_only_filter(self):
        for side in (-1, 1):
            faces = self.objects['habillage-racine' + str(side)]
            self.assertEqual({m for m, _ in faces}, {15})
        self.assertGreater(min(self.palette[15]), 100)
        self.assertLess(max(p[1] for p in self.points('grille-racine-gauche')), 0)
        self.assertNotIn('grille-racine-droite', self.objects)
        for side in (-1, 1):
            self.assertEqual({m for m, _ in self.objects['jonction-bleue' + str(side)]}, {14})

    def test_recessed_backrest_and_belt_aperture(self):
        points = self.points('dossier-arriere-moule')
        self.assertGreater(max(p[0] for p in points) - min(p[0] for p in points), .06)
        self.assertGreater(min(p[0] for p in points), 2.41)
        opening = self.points('passage-sangle-demi-lune')
        self.assertAlmostEqual(min(p[2] for p in opening), .20)
        self.assertAlmostEqual(max(p[2] for p in opening), .265)
        self.assertAlmostEqual(max(p[1] for p in opening), .065)
        self.assertAlmostEqual(min(p[1] for p in opening), -.065)
