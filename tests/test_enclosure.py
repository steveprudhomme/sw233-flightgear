"""Validate enclosure seams and animation geometry."""
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


class EnclosureTests(unittest.TestCase):
    def test_outer_shell_has_no_unpaired_edges(self):
        _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        edges = Counter()
        for name in ('fuselage', 'porte-peau', 'verriere', 'raccord-arriere',
                     'pare-brise', 'vitrage-droit', 'vitrage-gauche', 'raccord-vitre-droit'):
            for _, polygon in objects[name]:
                for a, b in zip(polygon, polygon[1:]+polygon[:1]):
                    edges[tuple(sorted((a, b)))] += 1
        self.assertTrue(edges)
        self.assertEqual(Counter(edges.values()), {2: len(edges)})

    def test_animation_parts_exist_and_cabin_has_no_deck(self):
        _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        config = ET.parse(ROOT/'src/SW233/Models/sw233-model.xml')
        names = set(objects) | {node.findtext('name') for node in config.findall('text')}
        for node in config.findall('.//object-name'):
            self.assertIn(node.text, names)
        for _, polygon in objects['fuselage']:
            x = sum(p[0] for p in polygon)/len(polygon)
            if .95 < x < 3.16:
                high = [p for p in polygon if p[2] >= .05]
                self.assertFalse(any(p[1] < -.2 for p in high) and
                                 any(p[1] > .2 for p in high))

    def test_panels_have_area_and_leaning_boundary(self):
        _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        for name in ('pare-brise', 'vitrage-gauche', 'vitrage-droit'):
            self.assertTrue(objects[name])
            for _, v in objects[name]:
                # FR : Les points de raccord peuvent être colinéaires ; vérifier toute la face.
                # EN: Seam vertices can be collinear; check the complete face.
                area2 = 0
                for q, r in zip(v[1:], v[2:]):
                    a = [q[i]-v[0][i] for i in range(3)]
                    b = [r[i]-v[0][i] for i in range(3)]
                    cross = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
                             a[0]*b[1]-a[1]*b[0]]
                    area2 += sum(c*c for c in cross)**.5
                self.assertGreater(area2, 1e-12)
        points = [p for _, v in objects['pare-brise'] for p in v]
        self.assertAlmostEqual(max(p[0] for p in points), 1.99)
        # FR : E1/E4 et photos : une porte droite, une fenêtre gauche distincte.
        # EN: E1/E4 and photographs: one right door, a separate left window.
        self.assertNotIn('contour-porte-1', set(objects))
        self.assertIn('contour-porte1', set(objects))

    def test_curved_shell_is_symmetric_and_finite(self):
        import math
        _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        for names in [('fuselage', 'porte-peau'), ('pare-brise', 'verriere', 'raccord-arriere',
                                      'vitrage-droit', 'vitrage-gauche', 'raccord-vitre-droit')]:
            points = {tuple(round(c, 5) for c in p)
                      for name in names for _, face in objects[name] for p in face}
            self.assertTrue(all(math.isfinite(c) for p in points for c in p))
            # AC3D writes five decimals: opposite half-way rounding can differ by 0.00001 m.
            sections = {}
            for x, y, z in points:
                sections.setdefault(x, []).append((y, z))
            for values in sections.values():
                for y, z in values:
                    # FR : La découpe droite ajoute des sommets, pas une nouvelle forme.
                    # EN: The right cut adds vertices, not a new shape.
                    # FR : Chaque sommet gauche original garde son équivalent droit.
                    # EN: Every original left vertex retains its right counterpart.
                    if y > 0:
                        continue
                    self.assertTrue(any(abs(y + other_y) <= 0.000011
                                        and abs(z - other_z) <= 0.000011
                                        for other_y, other_z in values))

    def test_interpolation_does_not_overshoot_station_bounds(self):
        from tools.airframe_geometry import CANOPY, HULL, interpolate
        for rows in (HULL, CANOPY):
            for left, right in zip(rows, rows[1:]):
                for column in range(1, len(left)):
                    for fraction in (.1, .25, .5, .75, .9):
                        value = interpolate(rows, left[0]+fraction*(right[0]-left[0]), column)
                        self.assertGreaterEqual(value, min(left[column], right[column])-1e-9)
                        self.assertLessEqual(value, max(left[column], right[column])+1e-9)

    def test_aft_crown_is_straight_in_exported_mesh(self):
        _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        root = [p for _, face in objects['aile1'] for p in face if abs(p[1]-.44)<1e-5]
        start = max(p[0] for p in root)
        start_z = max(p[2] for p in root if abs(p[0]-start)<1e-5) + .018
        sections = {}
        for name in ('fuselage', 'raccord-arriere'):
            for _, face in objects[name]:
                for x, y, z in face:
                    if x >= start - 1e-6:
                        sections[x] = max(sections.get(x, float('-inf')), z)
        self.assertGreater(len(sections), 10)
        self.assertAlmostEqual(sections[min(sections)], start_z, places=4)
        self.assertAlmostEqual(sections[7.61], .075, places=5)
        for x, z in sections.items():
            expected = start_z + (.075 - start_z) * (x - start) / (7.61 - start)
            self.assertLess(abs(z - expected), .00002)

    def test_manual_overall_dimensions(self):
        # Maintenance manual PDF 9, A2; metres, rounded AC3D vertices.
        _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
        wings = [p for n in ('aile-1', 'aile1') for _, f in objects[n] for p in f]
        tail = [p for n in ('empennage-1', 'empennage1', 'profondeur-1', 'profondeur1')
                for _, f in objects[n] for p in f]
        self.assertAlmostEqual(max(p[1] for p in wings)-min(p[1] for p in wings), 15.5448)
        self.assertAlmostEqual(max(p[1] for p in tail)-min(p[1] for p in tail), 2.3622)
        # FR : La corde est une distance, pas sa projection horizontale.
        # EN: Chord is a distance, not its horizontal projection.
        root = sorted(set(p for p in wings if abs(p[1]-.44)<1e-5))
        a,b = root[0],root[-1]
        self.assertAlmostEqual(((b[0]-a[0])**2+(b[2]-a[2])**2)**.5,1.524,delta=0.00002)
