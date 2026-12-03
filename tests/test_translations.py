"""FR : Vérifier les oublis de traduction et les liens cassés.
EN: Check missed translation updates and broken links.
"""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.translations import check, fingerprint


class TranslationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "docs/i18n").mkdir(parents=True)
        self.original = "# Guide\n\n```sh\npython -m tools.check\n```\n"
        (self.root / "guide.md").write_text(self.original, encoding="utf-8")
        (self.root / "guide.en.md").write_text(self.original, encoding="utf-8")
        self.manifest = dict(format=1, translations=[dict(
            source="guide.md", translation="guide.en.md",
            source_sha256=fingerprint(self.original))])
        self.save_manifest()

    def save_manifest(self):
        (self.root / "docs/i18n/traductions.json").write_text(
            json.dumps(self.manifest), encoding="utf-8")

    def test_valid_pair_and_line_endings(self):
        self.assertEqual(check(self.root), 1)
        self.assertEqual(fingerprint("text\r\n"), fingerprint("text\n"))

    def test_source_change_requires_review(self):
        (self.root / "guide.md").write_text(self.original + "New step\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "needs review"):
            check(self.root)

    def test_changed_command_is_rejected(self):
        (self.root / "guide.en.md").write_text(
            self.original.replace("tools.check", "tools.other"), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Command blocks differ"):
            check(self.root)

    def test_missing_local_link_is_rejected(self):
        (self.root / "guide.en.md").write_text(
            self.original + "[Missing](missing.md)\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing"):
            check(self.root)

    def test_outside_repository_pair_is_rejected(self):
        self.manifest["translations"][0]["source"] = "../outside.md"
        self.save_manifest()
        with self.assertRaisesRegex(ValueError, "external"):
            check(self.root)

    def test_duplicate_pair_is_rejected(self):
        self.manifest["translations"] *= 2
        self.save_manifest()
        with self.assertRaisesRegex(ValueError, "Duplicate"):
            check(self.root)
