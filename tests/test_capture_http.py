"""FR : Vérifier les refus entre captures et l’isolation du contexte enfant.
EN: Check rejection between captures and child-context isolation.
"""

import argparse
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

    def test_unbound_image_rejected_but_property_requests_work(self):
        with patch.object(http.os, 'environ', {}), \
                patch.object(http, 'raw_urlopen') as request:
            with self.assertRaises(CaptureWindowError):
                http.urlopen('http://127.0.0.1:18345/screenshot?type=jpg')
            request.assert_not_called()
            http.urlopen('http://127.0.0.1:18345/json/sim/initialized')
            request.assert_called_once()

    def test_owned_session_still_checks_window(self):
        with patch.object(http.os, 'environ', {}), \
                patch.object(http, 'raw_urlopen') as request, \
                patch.object(http, 'check_capture_window') as guard:
            http.urlopen('http://127.0.0.1:18345/screenshot?type=jpg', owned_pid=123)
            guard.assert_called_once_with(123)
            request.assert_called_once_with('http://127.0.0.1:18345/screenshot?type=jpg')

    def parser(self):
        parser = argparse.ArgumentParser()
        parser.add_argument('--port', type=int, default=18345)
        return parser

    def test_standalone_options_bind_only_after_preflight(self):
        environment = {}
        with patch.object(http.os, 'environ', environment), \
                patch('sys.argv', ['tool', '--capture-pid', '123',
                                   '--capture-session-id', 'owned']), \
                patch.object(http, 'check_context') as check:
            args = http.parse_capture_args(self.parser())
            self.assertEqual(args.capture_pid, 123)
            self.assertEqual(json.loads(environment[http.CONTEXT])['session_id'], 'owned')
            check.assert_called_once_with('http://127.0.0.1:18345/screenshot',
                                          environment[http.CONTEXT])

    def test_missing_standalone_options_stop_before_preflight(self):
        for options in [[], ['--capture-pid', '123'], ['--capture-session-id', 'owned']]:
            with self.subTest(options=options), patch.object(http.os, 'environ', {}), \
                    patch('sys.argv', ['tool', *options]), patch('sys.stderr', io.StringIO()), \
                    patch.object(http, 'check_context') as check:
                with self.assertRaises(SystemExit):
                    http.parse_capture_args(self.parser())
                check.assert_not_called()

    def test_inherited_context_preserved_and_checked(self):
        environment = self.binding()
        with patch.object(http.os, 'environ', environment), patch('sys.argv', ['tool']), \
                patch.object(http, 'check_context') as check:
            http.parse_capture_args(self.parser())
            self.assertEqual(environment, self.binding())
            check.assert_called_once()

    def test_explicit_options_cannot_replace_inherited_context(self):
        with patch.object(http.os, 'environ', self.binding()), \
                patch('sys.argv', ['tool', '--capture-pid', '456']), \
                patch('sys.stderr', io.StringIO()), patch.object(http, 'check_context') as check:
            with self.assertRaises(SystemExit):
                http.parse_capture_args(self.parser())
            check.assert_not_called()

    def test_failed_preflight_does_not_install_context(self):
        environment = {}
        with patch.object(http.os, 'environ', environment), \
                patch('sys.argv', ['tool', '--capture-pid', '123',
                                   '--capture-session-id', 'foreign']), \
                patch.object(http, 'check_context', side_effect=CaptureWindowError('foreign', {})):
            with self.assertRaises(CaptureWindowError):
                http.parse_capture_args(self.parser())
            self.assertNotIn(http.CONTEXT, environment)

    def test_inventory_uses_shared_transport_and_raw_diagnosis_does_not(self):
        root = Path(__file__).resolve().parents[1]
        for name in json.loads((root / 'docs/images/lot119/inventory.json').read_text()):
            source = (root / 'tools' / name).read_text(encoding='utf-8')
            self.assertIn('capture_http import parse_capture_args, urlopen', source, name)
            self.assertIn('args = parse_capture_args(', source, name)
            self.assertNotIn('urllib.request import urlopen', source, name)
        self.assertIn('urllib.request import urlopen',
                      (root / 'tools/capture_diagnosis.py').read_text(encoding='utf-8'))
        for name in ('glass_bench', 'reference_bench', 'tire_bench',
                     'wingtip_bench', 'rolling_bench', 'slope_bench'):
            source = (root / 'tools' / f'{name}.py').read_text(encoding='utf-8')
            self.assertIn('parse_capture_args(', source, name)


if __name__ == '__main__':
    unittest.main()
