"""FR : Refuser avant HTTP sans agir sur les fenêtres.
EN: Reject before HTTP without acting on windows.
"""

import unittest
from unittest.mock import patch

from tools.capture_window import CaptureWindowError, capture_startupinfo, check_capture_window
from tools.glass_bench import Session


def window(**changes):
    return dict({'handle': 12, 'visible': True, 'minimized': False,
                 'width': 1280, 'height': 720}, **changes)


class CaptureWindowTests(unittest.TestCase):
    def test_ready_owned_window_with_hidden_helpers(self):
        windows = [window(), window(visible=False, width=0)]
        with patch('tools.capture_window.window_state', return_value=windows) as read:
            result = check_capture_window(123)
            read.assert_called_once_with(123)
        self.assertEqual(result['status'], 'ready')
        self.assertEqual(result['windows'], windows)

    def test_minimized_missing_ambiguous_and_small_are_rejected_before_http(self):
        for windows in ([window(minimized=True)], [], [window(), window(handle=13)],
                        [window(width=1, height=1)], [window(visible=False)]):
            with (self.subTest(windows=windows),
                  patch('tools.capture_window.window_state', return_value=windows),
                  patch('tools.glass_bench.urlopen') as request):
                with self.assertRaises(CaptureWindowError) as error:
                    Session(18339, capture_pid=123).screenshot()
                request.assert_not_called()
                self.assertEqual(error.exception.report['status'], 'rejected')
                self.assertEqual(error.exception.report['pid'], 123)

    def test_window_read_failure_is_not_accepted(self):
        with patch('tools.capture_window.window_state', side_effect=OSError('failed')):
            with self.assertRaises(CaptureWindowError):
                check_capture_window(123)

    def test_unsupported_platform_is_explicit(self):
        with patch('tools.capture_window.window_state',
                   return_value={'unavailable': 'Windows only'}):
            self.assertEqual(check_capture_window(123)['status'], 'unsupported')

    def test_invalid_pid_never_inspects_other_processes(self):
        for pid in (None, True, -1, 0, '123'):
            with (self.subTest(pid=pid), patch('tools.capture_window.window_state') as read,
                  self.assertRaises(ValueError)):
                check_capture_window(pid)
            read.assert_not_called()

    def test_startup_requests_normal_window_without_activation(self):
        with (patch('tools.capture_window.subprocess.STARTUPINFO', create=True) as constructor,
              patch('tools.capture_window.subprocess.STARTF_USESHOWWINDOW', 1, create=True)):
            startup = capture_startupinfo()
            self.assertIs(startup, constructor.return_value)
            self.assertEqual(startup.wShowWindow, 4)


if __name__ == '__main__':
    unittest.main()
