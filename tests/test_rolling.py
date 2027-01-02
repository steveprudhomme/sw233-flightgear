import json
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from tools.rolling_bench import script, summarize


class RollingTests(unittest.TestCase):
    def test_invalid_duration_or_speed(self):
        for duration, speed in [(0, 1), (61, 1), (float("nan"), 1), (3, -1), (3, float("inf"))]:
            with self.assertRaises(ValueError):
                script(duration, speed)

    def test_contact_loss_and_missing_plane(self):
        rows = [
            dict(wow=w, height_m=h, slope_x=0, slope_y=0, offset_m=0.02, speed_kt=4, mode=m)
            for w, h, m in [(1, 0.03, "terrain"), (0, 0.03, "airborne"), (1, None, "fallback-flat")]
        ]
        report = summarize(rows)
        self.assertEqual(report["measured_contact_samples"], 1)
        self.assertEqual(report["airborne_samples"], 1)
        self.assertEqual(report["fallback_samples"], 1)
        self.assertAlmostEqual(report["min_residual_m"], -0.01, places=5)
        self.assertNotIn("residual_m", rows[1])
        self.assertNotIn("residual_m", rows[2])

    def test_empty_record_rejected(self):
        with self.assertRaises(ValueError):
            summarize([])


class SessionLifetimeTests(unittest.TestCase):
    def test_owned_process_closed_after_success_or_failure(self):
        from tools.rolling_session import run

        for fail in [False, True]:
            with self.subTest(fail=fail), TemporaryDirectory() as tmp:
                root = Path(tmp)
                (root / "ramps.json").write_text(
                    json.dumps([dict(index=1, latitude=45, longitude=-73, angle_x=25, angle_y=0)]),
                    encoding="utf-8",
                )
                process = MagicMock()
                process.poll.return_value = None
                session = MagicMock()
                session.get.side_effect = lambda path: {
                    "/sim/sceneryloaded": True,
                    "/sim/initialized": True,
                    "/sim/flight-model": "jsb",
                    "/sim/sw233/test-session-id": "owned-session",
                }[path]
                session.screenshot.return_value = b"image"
                with (
                    patch("tools.rolling_session.subprocess.Popen", return_value=process),
                    patch("tools.rolling_session.Session", return_value=session),
                    patch("tools.rolling_session.time.sleep"),
                    patch("tools.rolling_session.check_capture_window",
                          return_value={"status": "ready"}),
                    patch("tools.rolling_session.socket.socket"),
                    patch("tools.rolling_session.uuid4",
                          return_value=MagicMock(hex="owned-session")),
                    patch("tools.rolling_session.execute"),
                    patch(
                        "tools.rolling_session.record",
                        side_effect=RuntimeError("test") if fail else None,
                    ),
                ):
                    args = (root / "fgfs", root, root, root, root, 1, root / "out", 18200)
                    if fail:
                        with self.assertRaises(RuntimeError):
                            run(*args)
                    else:
                        run(*args)
                process.terminate.assert_called_once()
                process.wait.assert_called_once_with(timeout=10)


class SessionProtectionTests(unittest.TestCase):
    def test_invalid_port_rejected_before_launch(self):
        from tools.rolling_session import run

        for port in (0, 65536, -1, True):
            with self.subTest(port=port), patch("tools.rolling_session.subprocess.Popen") as launch:
                with self.assertRaises(ValueError):
                    run(*(Path("missing"),) * 5, 0, Path("out"), port)
                launch.assert_not_called()

    def test_shutdown_escalates_only_after_timeout(self):
        from tools.rolling_session import stop_owned

        process = MagicMock()
        process.poll.return_value = None
        process.wait.side_effect = [subprocess.TimeoutExpired("fgfs", 10), None]
        stop_owned(process)
        process.terminate.assert_called_once()
        process.kill.assert_called_once()
        self.assertEqual([c.kwargs for c in process.wait.call_args_list],
                         [dict(timeout=10), dict(timeout=5)])

    def test_exited_process_is_not_terminated_again(self):
        from tools.rolling_session import stop_owned

        process = MagicMock()
        process.poll.return_value = 1
        stop_owned(process)
        process.terminate.assert_not_called()
        process.kill.assert_not_called()

    def test_foreign_session_receives_no_command(self):
        from tools.rolling_session import run

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ramps.json").write_text(
                json.dumps([dict(index=0, latitude=45, longitude=-73, angle_x=0, angle_y=0)]),
                encoding="utf-8",
            )
            process = MagicMock()
            process.poll.return_value = None
            session = MagicMock()
            session.get.side_effect = lambda path: {
                "/sim/sceneryloaded": True,
                "/sim/initialized": True,
                "/sim/flight-model": "jsb",
                "/sim/sw233/test-session-id": "foreign-session",
            }[path]
            with (
                patch("tools.rolling_session.subprocess.Popen", return_value=process),
                patch("tools.rolling_session.socket.socket"),
                patch("tools.rolling_session.Session", return_value=session),
                patch("tools.rolling_session.execute") as command,
                patch("tools.rolling_session.record") as record,
            ):
                with self.assertRaisesRegex(RuntimeError, "foreign"):
                    run(root / "fgfs", root, root, root, root, 0, root / "out")
                command.assert_not_called()
                record.assert_not_called()
                session.screenshot.assert_not_called()
            process.terminate.assert_called_once()

    def test_loading_timeout_closes_owned_process(self):
        from tools.rolling_session import run

        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "ramps.json").write_text(
                json.dumps([dict(index=0, latitude=45, longitude=-73, angle_x=0, angle_y=0)]),
                encoding="utf-8",
            )
            process = MagicMock()
            process.poll.return_value = None
            session = MagicMock()
            session.get.return_value = False
            with (
                patch("tools.rolling_session.subprocess.Popen", return_value=process),
                patch("tools.rolling_session.socket.socket"),
                patch("tools.rolling_session.Session", return_value=session),
                patch("tools.rolling_session.time.monotonic", side_effect=[0, 91]),
                patch("tools.rolling_session.execute") as command,
            ):
                with self.assertRaises(TimeoutError):
                    run(root / "fgfs", root, root, root, root, 0, root / "out")
                command.assert_not_called()
            process.terminate.assert_called_once()
