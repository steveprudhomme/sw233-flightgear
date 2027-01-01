"""FR : Conserver les refus et fermer la séance du diagnostic.
EN: Preserve rejections and close the diagnostic session.
"""

import hashlib
import io
import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import MagicMock, patch

from PIL import Image

from tools.capture_diagnosis import inspect_response, run, set_window_state, snapshot


def picture(size):
    image = Image.new('RGB', size, 'blue')
    image.putpixel((0, 0), (255, 0, 0))
    stream = io.BytesIO()
    image.save(stream, format='PNG')
    return stream.getvalue()


class DiagnosisTests(unittest.TestCase):
    def test_rejected_dimensions_and_hash_are_retained(self):
        data = picture((1, 1))
        result = inspect_response(data)
        self.assertFalse(result['accepted'])
        self.assertEqual((result['width'], result['height']), (1, 1))
        self.assertEqual(result['sha256'], hashlib.sha256(data).hexdigest())

    def test_unreadable_response_is_rejected(self):
        result = inspect_response(b'<html>error</html>')
        self.assertFalse(result['accepted'])
        self.assertNotIn('width', result)

    def test_valid_response_is_accepted(self):
        self.assertTrue(inspect_response(picture((320, 180)))['accepted'])

    def test_missing_optional_property_is_recorded(self):
        fg = MagicMock()
        fg.get.side_effect = OSError('404')
        self.assertTrue(all(v == {'unavailable': '404'} for v in snapshot(fg).values()))

    def test_window_cycle_targets_only_owned_visible_window(self):
        windows = [{'handle': 123, 'visible': True}, {'handle': 456, 'visible': False}]
        with (patch('tools.capture_diagnosis.window_state', return_value=windows) as read,
              patch('tools.capture_diagnosis.ctypes.windll', create=True) as library):
            set_window_state(789, True)
            read.assert_called_once_with(789)
            library.user32.ShowWindow.assert_called_once_with(123, 6)

    def test_ambiguous_window_is_not_changed(self):
        with (patch('tools.capture_diagnosis.window_state', return_value=[]),
              patch('tools.capture_diagnosis.ctypes.windll', create=True) as library):
            with self.assertRaisesRegex(RuntimeError, 'Ambiguous'):
                set_window_state(789, False)
            library.user32.ShowWindow.assert_not_called()

    def exercise(self, fail_loading=False):
        with tempfile.TemporaryDirectory() as temp:
            args = Namespace(output=Path(temp) / 'run', port=18339, fgfs=Path('fgfs'),
                             fg_root=Path('data'), package=Path('package'),
                             scenery=Path('scenery'), prepare_visuals=False, window_cycle=False)
            process = MagicMock()
            process.poll.return_value = None
            session = MagicMock()
            session.get.return_value = True
            data = [picture((1, 1))] + [picture((320, 180))] * 7
            responses = []
            for payload in data:
                response = MagicMock()
                response.__enter__.return_value = response
                response.read.return_value = payload
                response.status, response.headers = 200, {'Content-Type': 'image/png'}
                responses.append(response)

            def close(_):
                process.poll.return_value = 0

            with (patch('tools.capture_diagnosis.socket.socket'),
                  patch('tools.capture_diagnosis.uuid4', return_value=Namespace(hex=True)),
                  patch('tools.capture_diagnosis.subprocess.Popen', return_value=process),
                  patch('tools.capture_diagnosis.Session', return_value=session),
                  patch('tools.capture_diagnosis.stop_owned', side_effect=close) as stop,
                  patch('tools.capture_diagnosis.window_state', return_value=[]),
                  patch('tools.capture_diagnosis.time.sleep'),
                  patch('tools.capture_diagnosis.urlopen', side_effect=responses) as request):
                if fail_loading:
                    session.get.side_effect = RuntimeError('failed')
                result = run(args)
                stop.assert_called_once_with(process)
                self.assertTrue(result['session_closed'])
                self.assertEqual(json.loads((args.output / 'report.json').read_text()), result)
                if not fail_loading:
                    self.assertEqual(request.call_count, 8)
                    self.assertEqual((args.output / 'rejected/00-jpg.bin').read_bytes(), data[0])
                    self.assertEqual(len(list((args.output / 'accepted').iterdir())), 7)
                return result

    def test_later_success_never_erases_initial_rejection(self):
        result = self.exercise()
        self.assertTrue(result['completed'])
        self.assertFalse(result['all_accepted'])
        self.assertEqual(len(result['samples']), 8)

    def test_unexpected_error_still_closes_owned_process(self):
        result = self.exercise(fail_loading=True)
        self.assertFalse(result['completed'])
        self.assertEqual(result['error'], 'failed')


if __name__ == '__main__':
    unittest.main()
