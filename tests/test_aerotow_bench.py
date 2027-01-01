"""FR : Détecter une inversion de repère ou un résultat non numérique.
EN: Detect frame-sign errors or non-finite results.
"""

import unittest

from tools.aerotow_bench import check_alignment


class AlignmentTests(unittest.TestCase):
    def test_conversion_with_nonzero_lateral_offset(self):
        check_alignment([.535, .12, -.425], [-.535, -.12, -.425])

    def test_wrong_sign_or_missing_axis_is_rejected(self):
        for local in ([.535, -.12, -.425], [-.535, .12, -.425], [-.535, -.12]):
            with self.subTest(local=local), self.assertRaises(RuntimeError):
                check_alignment([.535, .12, -.425], local)

    def test_nan_cannot_pass(self):
        with self.assertRaises(RuntimeError):
            check_alignment([.535, 0, -.425], [float('nan'), 0, -.425])


if __name__ == '__main__':
    unittest.main()
