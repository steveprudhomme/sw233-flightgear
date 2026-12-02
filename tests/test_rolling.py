import unittest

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
