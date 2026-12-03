"""FR : Vérifier les noms accentués avec un vrai index Git temporaire.
EN: Check accented names using a real temporary Git index.
"""
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from tools import check


class SourcePathTests(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.addCleanup(patch.stopall)
        patch.object(check, "ROOT", self.root).start()
        self.run_git("init", "--quiet")
        self.run_git("config", "core.quotePath", "true")
        source = self.root / "src/SW233"
        source.mkdir(parents=True)
        (source / "model.ac").write_text("AC3Db\n", encoding="utf-8")
        (source / "sw233-set.xml").write_text(
            "<PropertyList><sim><model><path>Aircraft/SW233/model.ac</path>"
            "</model></sim></PropertyList>\n", encoding="utf-8")
        axes = "".join(f'<axis name="{name}"/>' for name in
                       ("LIFT", "DRAG", "SIDE", "ROLL", "PITCH", "YAW"))
        (source / "sw233.xml").write_text(
            f"<fdm_config><aerodynamics>{axes}</aerodynamics></fdm_config>\n",
            encoding="utf-8")
        self.name = "guide été du modèle.md"
        (self.root / self.name).write_text("# Guide\n", encoding="utf-8")
        self.run_git("add", ".")

    def run_git(self, *args):
        return subprocess.check_output(
            ["git", *args], cwd=self.root, text=True, encoding="utf-8")

    def test_quoted_accented_path_is_read_as_actual_filename(self):
        # FR : Montrer le cas réel qui échouait avant la séparation NUL.
        # EN: Demonstrate the real case that failed before NUL separation.
        self.assertNotIn(self.name, self.run_git("ls-files").splitlines())
        check.check_sources()

    def test_invalid_accented_file_is_not_skipped(self):
        (self.root / self.name).write_text("Missing newline", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing final newline"):
            check.check_sources()

    def test_untracked_build_output_is_ignored(self):
        (self.root / "build").mkdir()
        (self.root / "build/generated.md").write_text("Not a source", encoding="utf-8")
        check.check_sources()

    def test_tracked_build_output_is_rejected(self):
        (self.root / "build").mkdir()
        (self.root / "build/generated.md").write_text("Generated\n", encoding="utf-8")
        self.run_git("add", "build/generated.md")
        with self.assertRaisesRegex(ValueError, "Generated/private"):
            check.check_sources()
