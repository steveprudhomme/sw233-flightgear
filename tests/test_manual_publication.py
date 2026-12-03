"""FR : Contrôles de publication sans moteurs externes. EN: Checks without external engines."""

import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from tools.manual_pdf import InfoWriter, check_html, roff_escape, texinfo_escape


class PublicationTests(unittest.TestCase):
    def test_escapes_preserve_literal_commands(self):
        self.assertEqual(texinfo_escape("@{value}"), "@@@{value@}")
        self.assertEqual(
            roff_escape(".SH injected\n--help"), r"\&.SH injected" + "\n" + r"\-\-help"
        )

    def test_unknown_info_content_fails(self):
        writer = InfoWriter([], "fr")
        with self.assertRaisesRegex(ValueError, "Unknown Info element"):
            writer.node(ET.fromstring("<unsupported>Keep this text</unsupported>"))

    def test_missing_html_resource_fails(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            (folder / "index.html").write_text('<img src="absent.jpg">', encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Invalid HTML link"):
                check_html(folder)

    def test_network_image_fails_offline_contract(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            (folder / "index.html").write_text(
                '<img src="https://example.com/image.jpg">', encoding="utf-8"
            )
            with self.assertRaisesRegex(ValueError, "Network resource"):
                check_html(folder)

    def test_eight_local_pages_allow_external_reading_links(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            for number in range(8):
                (folder / f"{number}.html").write_text(
                    '<a href="https://example.com/guide">Guide</a>', encoding="utf-8"
                )
            self.assertEqual(check_html(folder), 8)


if __name__ == "__main__":
    unittest.main()
