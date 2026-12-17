"""FR : Cotes J1 du contour exporté. EN: J1 dimensions of the exported outline."""
import unittest
from pathlib import Path

from tools.airframe_geometry import ROOT_X, wing_local
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


class WingPlanformTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        _, cls.objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')

    def sections(self):
        sections = {}
        for _, face in self.objects['aile1']:
            for x, y, z in face:
                raw_x = wing_local((x,y,z))[0]
                sections.setdefault(y, set()).add(raw_x)
        return [(y,min(xs),max(xs)-min(xs)) for y,xs in sorted(sections.items())]

    def test_j1_stations_chords_and_setback(self):
        rows = self.sections()
        self.assertGreater(len(rows), 3)
        rows = [row for row in rows if any(abs(row[0]-y) < 1e-5
                                         for y in (.44, 3.4417, 7.7724))]
        self.assertEqual(len(rows), 3)
        for (y,le,chord),(station,setback,width) in zip(
                rows[1:], ((3.4417,0,1.524),(7.7724,.2286,.762))):
            self.assertAlmostEqual(y, station, places=5)
            self.assertAlmostEqual(le-ROOT_X, setback, delta=.00002)
            self.assertAlmostEqual(chord, width, delta=.00002)

    def test_j1_full_planform_area_and_mirror(self):
        rows = [row for row in self.sections()
                if any(abs(row[0]-y) < 1e-5 for y in (.44, 3.4417, 7.7724))]
        # FR : Enveloppe nominale ; les ailerons séparés sont contrôlés à part.
        # EN: Nominal envelope; separate ailerons are checked independently.
        # FR : Inclure le prolongement nominal masqué par le fuselage au centre.
        # EN: Include the nominal extension hidden by the fuselage at the center.
        half = rows[0][0]*rows[0][2]
        half += sum((b[0]-a[0])*(a[2]+b[2])/2 for a,b in zip(rows,rows[1:]))
        self.assertAlmostEqual(2*half/.09290304, 219.48, delta=.02)
        left = {p for _,f in self.objects['aile-1'] for p in f}
        right = {p for _,f in self.objects['aile1'] for p in f}
        self.assertEqual({(x,-y,z) for x,y,z in left}, right)
