"""FR : Vérifier les anciens chemins avant toute preuve enregistrée.
EN: Check legacy paths before any evidence is saved.
"""
import ast
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

from tools import airframe_bench, capture_preview
from tools.capture_validation import CaptureError

ROOT = Path(__file__).resolve().parents[1]


def picture(fmt='JPEG', uniform=False):
    image = Image.new('RGB', (1280, 720), 'black')
    if not uniform:
        image.paste('white', (0, 0, 640, 720))
    out = io.BytesIO()
    image.save(out, fmt)
    return out.getvalue()


class LegacyCaptureTests(unittest.TestCase):
    def test_all_direct_paths_validate_before_writing(self):
        # FR : Le garde-fou repère un nouvel accès direct oublié lors d'une migration.
        # EN: This guard detects a new direct path missed during migration.
        count = 0
        for path in (ROOT / 'tools').glob('*.py'):
            source = path.read_text(encoding='utf-8')
            if '/screenshot?' not in source:
                continue
            tree = ast.parse(source)
            imports = [n for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)
                       and n.module in ('capture_validation', 'tools.capture_validation')]
            with self.subTest(tool=path.name):
                self.assertTrue(imports)
                # FR : Le diagnostic conserve les refus à part et teste leur statut.
                # EN: Diagnostics retain rejections separately and test their status.
                helper = ('inspect_response' if path.name == 'capture_diagnosis.py'
                          else 'validate_capture')
                calls = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Call)
                         and isinstance(n.func, ast.Name) and n.func.id == helper]
                if helper == 'inspect_response':
                    wrapper = next(n for n in tree.body if isinstance(n, ast.FunctionDef)
                                   and n.name == helper)
                    self.assertTrue(any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                                        and n.func.id == 'validate_capture'
                                        for n in ast.walk(wrapper)))
                for line, text in enumerate(source.splitlines(), 1):
                    if '/screenshot?' in text:
                        self.assertTrue(any(line < n <= line + 5 for n in calls), path.name)
            count += 1
        self.assertGreaterEqual(count, 25)

    def preview(self, data, folder):
        def response(url, **kwargs):
            if '/screenshot?' in url:
                return io.BytesIO(data)
            name = url.split('/json', 1)[1]
            value = {'/sim/aircraft': 'sw233', '/sim/freeze/master': True,
                     '/position/altitude-ft': 5000}.get(name, 1)
            return io.BytesIO(json.dumps({'value': value}).encode())
        with patch.object(capture_preview, 'urlopen', side_effect=response), \
                patch.object(capture_preview, 'execute') as command, \
                patch.object(capture_preview.time, 'sleep'):
            try:
                capture_preview.capture(folder, 18336)
            finally:
                # FR : Restaurer les cinq réglages de caméra même après un refus.
                # EN: Restore all five camera settings even after rejection.
                self.assertEqual(command.call_count, 10)

    def test_jpeg_rejected_before_image_and_metadata(self):
        for data in (b'', b'<html>error</html>', picture(uniform=True), picture()[:-50]):
            with self.subTest(length=len(data)), tempfile.TemporaryDirectory() as tmp:
                folder = Path(tmp) / 'capture'
                with self.assertRaises(CaptureError):
                    self.preview(data, folder)
                self.assertFalse(list(folder.glob('*.jpg')))
                self.assertFalse((folder / 'capture.json').exists())

    def test_jpeg_bytes_preserved(self):
        data = picture()
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'capture'
            self.preview(data, folder)
            self.assertEqual((folder / 'exterior.jpg').read_bytes(), data)

    def test_png_rejection_restores_properties_and_records_failure(self):
        class FakeSession:
            base = 'http://127.0.0.1:18336'

            def __init__(self):
                self.values = {'/sim/aircraft': 'sw233', '/sim/flight-model': 'null'}

            def get(self, path):
                return self.values.get(path, 0)

            def put(self, path, value):
                self.values[path] = value

        fg = FakeSession()
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'png'
            with patch.object(airframe_bench, 'Session', return_value=fg), \
                    patch.object(airframe_bench.time, 'sleep'), \
                    patch.object(airframe_bench, 'urlopen',
                                 return_value=io.BytesIO(picture('PNG', uniform=True))):
                with self.assertRaises(CaptureError):
                    airframe_bench.capture(folder, 18336)
            report = json.loads((folder / 'checks.json').read_text())
            self.assertTrue(report['restored'])
            self.assertIn('Uniform capture', report['error'])
            self.assertEqual(report['frames'], [])
            self.assertFalse(list(folder.glob('*.png')))


if __name__ == '__main__':
    unittest.main()
