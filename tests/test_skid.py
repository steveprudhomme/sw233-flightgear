"""FR : Contrôler la semelle fermée et ses contacts réels.
EN: Check the closed shoe and its actual contact locations.
"""
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


class SkidTests(unittest.TestCase):
    def test_shoe_and_supports_are_closed(self):
        _, objects = read_mesh(ROOT / "src/SW233/Models/sw233.ac")
        edges = Counter()
        for _, face in objects["patin"]:
            for a, b in zip(face, face[1:] + face[:1]):
                edges[tuple(sorted((a, b)))] += 1
        self.assertTrue(edges)
        self.assertEqual(set(edges.values()), {2})

    def test_all_skid_contacts_touch_the_exported_shoe(self):
        _, objects = read_mesh(ROOT / "src/SW233/Models/sw233.ac")
        vertices = [p for _, face in objects["patin"] for p in face]
        config = ET.parse(ROOT / "src/SW233/sw233.xml")
        contacts = [n for n in config.findall("ground_reactions/contact")
                    if "skid" in n.attrib["name"]]
        self.assertEqual(len(contacts), 6)
        for node in contacts:
            loc = node.find("location")
            x = float(loc.findtext("x")) * .0254
            z = float(loc.findtext("z")) * .0254
            section = [p for p in vertices if abs(p[0]-x) < .00001]
            self.assertTrue(section, node.attrib["name"])
            self.assertAlmostEqual(z, min(p[2] for p in section), places=5)
