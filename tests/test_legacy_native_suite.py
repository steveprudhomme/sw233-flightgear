"""FR : Vérifier l'isolation et la fermeture du lanceur natif.
EN: Check native runner isolation and shutdown.
"""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from tools import legacy_native_suite as suite
from tools.capture_window import CaptureWindowError


class NativeSuiteTests(unittest.TestCase):
    def test_inventory_has_exactly_the_remaining_tools(self):
        self.assertEqual(len(suite.TOOLS), 22)
        self.assertEqual(len(set(suite.TOOLS)), 22)
        self.assertNotIn('airframe_bench', suite.TOOLS)
        self.assertNotIn('capture_preview', suite.TOOLS)

    def run_failure(self, foreign=False, window_failure=False):
        with tempfile.TemporaryDirectory() as tmp:
            args = SimpleNamespace(output=Path(tmp), port=0, fgfs=Path('fgfs'),
                                   fg_root=Path('data'), scenery=Path('scenery'),
                                   package=Path('package'))
            fg_process = MagicMock()
            fg_process.pid = 123
            fg_process.poll.return_value = None
            child = MagicMock()
            child.wait.side_effect = subprocess.TimeoutExpired('tool', 600)
            session = MagicMock()
            session.get.side_effect = lambda path: (
                ('foreign' if foreign else 'owned') if path == suite.SESSION_ID else True)

            def stop(process):
                process.poll.return_value = 0

            with patch.object(suite, 'Session', return_value=session), \
                    patch.object(suite, 'uuid4', return_value=SimpleNamespace(hex='owned')), \
                    patch.object(suite.subprocess, 'Popen',
                                 side_effect=[fg_process, child]) as launch, \
                    patch.object(suite, 'execute'), patch.object(suite.time, 'sleep'), \
                    patch.object(suite, 'check_capture_window', return_value={'status': 'ready'},
                                 side_effect=CaptureWindowError('Minimized window', {'pid': 123})
                                 if window_failure else None) as guard, \
                    patch.object(suite, 'stop_owned', side_effect=stop) as close:
                result = suite.run_case(args, 'airspeed_bench')
                if foreign:
                    guard.assert_not_called()
                if not foreign and not window_failure:
                    child_env = launch.call_args.kwargs['env']
                    binding = json.loads(child_env[suite.CONTEXT])
                    self.assertEqual(binding['pid'], 123)
                    self.assertEqual(binding['session_id'], 'owned')
                    self.assertIsNot(child_env, os.environ)
                    self.assertEqual(child_env.get('PATH'), os.environ.get('PATH'))
            self.assertFalse(result['passed'])
            self.assertTrue(result['session_closed'])
            report = json.loads(
                (Path(tmp) / 'airspeed_bench/report.json').read_text(encoding='utf-8'))
            self.assertEqual(report, result)
            self.assertEqual(result['images'], [])
            return result, close.call_count

    def test_foreign_session_aborts_before_tool_launch(self):
        result, closed = self.run_failure(foreign=True)
        self.assertIn('Foreign session', result['error'])
        self.assertEqual(closed, 1)

    def test_timeout_closes_owned_tool_and_simulator(self):
        result, closed = self.run_failure()
        self.assertIn('timed out', result['error'])
        self.assertEqual(closed, 2)

    def test_window_rejection_closes_simulator_before_tool_launch(self):
        result, closed = self.run_failure(window_failure=True)
        self.assertEqual(result['window_preflight']['status'], 'rejected')
        self.assertIn('Minimized window', result['error'])
        self.assertNotIn('command', result)
        self.assertEqual(closed, 1)


if __name__ == '__main__':
    unittest.main()
