"""FR : Préserver le dossier d’exercice et l’ordre des recettes.
EN: Protect the practice folder and preserve recipe order.
"""
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import check_workbook


class WorkbookTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.pages = self.root / "docs/construction"
        self.pages.mkdir(parents=True)
        (self.root / "src/SW233").mkdir(parents=True)
        self.destination = self.root / "practice"
        patcher = patch.object(check_workbook, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    @staticmethod
    def block(name, text="pass"):
        return f"<!-- atelier-fichier: {name} -->\n```python\n{text}\n```\n"

    def test_invalid_path_does_not_write_any_fragment(self):
        for name in ("../outside.py", "C:/outside.py", "C:outside.py", "a\\b.py", "."):
            with self.subTest(name=name):
                (self.pages / "01.md").write_text(
                    self.block("good.py") + self.block(name), encoding="utf-8")
                with patch.object(check_workbook.subprocess, "run") as run:
                    with self.assertRaisesRegex(ValueError, "Invalid recipe path"):
                        check_workbook.rebuild(self.destination)
                    run.assert_not_called()
                self.assertFalse(self.destination.exists())
                self.assertFalse((self.root / "outside.py").exists())

    def test_existing_folder_is_untouched(self):
        self.destination.mkdir()
        note = self.destination / "notes.txt"
        note.write_text("Keep", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            check_workbook.rebuild(self.destination)
        self.assertEqual(note.read_text(encoding="utf-8"), "Keep")

    def test_empty_lessons_are_rejected_before_writing(self):
        with self.assertRaisesRegex(ValueError, "No recipes"):
            check_workbook.rebuild(self.destination)
        self.assertFalse(self.destination.exists())

    def test_ordered_reconstruction_and_recipe_comparison(self):
        recipes = ("tools/panel.py", "tools/crew.py", "tools/livery.py",
                   "tools/airframe_geometry.py", "tools/aileron_geometry.py")
        (self.root / "tools").mkdir()
        content = self.block("fabrique.py") + self.block("dynamique.py")
        for recipe in recipes:
            (self.root / recipe).write_text("pass\n", encoding="utf-8")
            content += self.block(recipe)
        (self.pages / "01.md").write_text(content + self.block("order.py", "first = 1"),
                                         encoding="utf-8")
        (self.pages / "02.md").write_text(self.block("order.py", "second = 2"),
                                         encoding="utf-8")
        with patch.object(check_workbook.subprocess, "run") as run:
            check_workbook.rebuild(self.destination)
        self.assertEqual([call.args[0][1] for call in run.call_args_list],
                         ["fabrique.py", "dynamique.py"])
        self.assertEqual((self.destination / "order.py").read_text(encoding="utf-8"),
                         "first = 1\nsecond = 2\n")
