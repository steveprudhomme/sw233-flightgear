"""FR : Vérifier les refus entre captures et l’isolation du contexte enfant.
EN: Check rejection between captures and child-context isolation.
"""

import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools import capture_http as http
from tools.capture_window import CaptureWindowError


class CaptureHTTPTests(unittest.TestCase):
    def binding(self, **extra):
        return {http.CONTEXT: json.dumps({'pid': 123, 'port': 18345,
                                         'session_id': 'owned', **extra})}

    def test_each_image_rechecks_and_rejects_before_http(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / 'reject.jsonl'
            with patch.object(http.os, 'environ', self.binding(rejections=str(report))), \
                    patch.object(http, 'check_capture_window', side_effect=[
                        {'status': 'ready'},
                        CaptureWindowError('minimized', {'pid': 123})]) as guard, \
                    patch.object(http, 'raw_urlopen', side_effect=[
                        io.BytesIO(b'{"value":"owned"}'), io.BytesIO(b'image')]) as request:
                http.urlopen('http://127.0.0.1:18345/screenshot?type=jpg')
                self.assertEqual(request.call_count, 2)
                with self.assertRaises(CaptureWindowError):
                    http.urlopen('http://127.0.0.1:18345/screenshot?type=png')
                self.assertEqual(request.call_count, 2)
                self.assertEqual(guard.call_count, 2)
            self.assertEqual(json.loads(report.read_text())['status'], 'rejected')

    def test_foreign_destination_never_inspects_window_or_sends_request(self):
        with patch.object(http.os, 'environ', self.binding()), \
                patch.object(http, 'check_capture_window') as guard, \
                patch.object(http, 'raw_urlopen') as request:
            with self.assertRaises(CaptureWindowError):
                http.urlopen('http://127.0.0.1:18346/screenshot?type=jpg')
            guard.assert_not_called()
            request.assert_not_called()

    def test_reused_port_never_requests_image(self):
        with patch.object(http.os, 'environ', self.binding()), \
                patch.object(http, 'check_capture_window', return_value={'status': 'ready'}), \
                patch.object(http, 'raw_urlopen', return_value=io.BytesIO(
                    b'{"value":"foreign"}')) as request:
            with self.assertRaises(CaptureWindowError):
                http.urlopen('http://127.0.0.1:18345/screenshot?type=jpg')
            self.assertEqual(request.call_count, 1)
            self.assertIn('/json/', request.call_args.args[0])

    def test_invalid_context_rejects_without_http(self):
        for context in ['invalid', '[]', '{}', '{"pid":123,"port":false,"session_id":"x"}']:
            with self.subTest(context=context), \
                    patch.object(http.os, 'environ', {http.CONTEXT: context}), \
                    patch.object(http, 'raw_urlopen') as request:
                with self.assertRaises(CaptureWindowError):
                    http.urlopen('http://127.0.0.1:18345/screenshot?type=jpg')
                request.assert_not_called()

    def test_property_requests_and_unbound_sessions_keep_existing_behavior(self):
        with patch.object(http.os, 'environ', {}), \
                patch.object(http, 'raw_urlopen') as request, \
                patch.object(http, 'check_capture_window') as guard:
            http.urlopen('http://127.0.0.1:18345/screenshot?type=jpg', timeout=20)
            request.assert_called_once_with(
                'http://127.0.0.1:18345/screenshot?type=jpg', timeout=20)
            with patch.object(http.os, 'environ', {http.CONTEXT: 'invalid'}):
                http.urlopen('http://127.0.0.1:18345/json/sim/initialized')
            guard.assert_not_called()

    def test_inventory_uses_shared_transport_and_raw_diagnosis_does_not(self):
        root = Path(__file__).resolve().parents[1]
        for name in json.loads((root / 'docs/images/lot119/inventory.json').read_text()):
            source = (root / 'tools' / name).read_text(encoding='utf-8')
            self.assertIn('capture_http import urlopen', source, name)
            self.assertNotIn('urllib.request import urlopen', source, name)
        self.assertIn('urllib.request import urlopen',
                      (root / 'tools/capture_diagnosis.py').read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
