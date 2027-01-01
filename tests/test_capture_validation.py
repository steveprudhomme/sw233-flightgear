"""FR : Couvrir les réponses vides et conserver les captures valides intactes.
EN: Cover empty responses and preserve valid captures unchanged.
"""

import io
import unittest
from unittest.mock import patch

from PIL import Image

from tools.capture_validation import CaptureError, validate_capture
from tools.glass_bench import Session


def picture(size=(320, 180), colour=(0, 0, 0), varied=True, fmt='PNG'):
    image = Image.new('RGB', size, colour)
    if varied:
        image.paste((80, 90, 100), (0, 0, size[0] // 2, size[1]))
    result = io.BytesIO()
    image.save(result, format=fmt)
    return result.getvalue()


class CaptureTests(unittest.TestCase):
    def test_valid_jpeg_and_png(self):
        for fmt in ('JPEG', 'PNG'):
            with self.subTest(fmt=fmt):
                self.assertEqual(validate_capture(picture(fmt=fmt)),
                                 {'width': 320, 'height': 180})

    def test_empty_html_and_truncated_data(self):
        jpeg = picture(fmt='JPEG')
        for data in (b'', b'<html>server error</html>', jpeg[:len(jpeg) // 2], jpeg[:-50]):
            with self.subTest(length=len(data)), self.assertRaises(CaptureError):
                validate_capture(data)

    def test_tiny_or_one_short_dimension(self):
        for size in ((1, 1), (319, 720), (1280, 179)):
            with self.subTest(size=size), self.assertRaises(CaptureError):
                validate_capture(picture(size=size))

    def test_uniform_black_white_or_colour(self):
        for colour in ((0, 0, 0), (255, 255, 255), (18, 49, 102)):
            with self.subTest(colour=colour), self.assertRaises(CaptureError):
                validate_capture(picture(colour=colour, varied=False))

    def test_invisible_rgb_variation_is_rejected(self):
        image = Image.new('RGBA', (320, 180), (255, 0, 0, 0))
        image.putpixel((0, 0), (0, 255, 0, 0))
        out = io.BytesIO()
        image.save(out, format='PNG')
        with self.assertRaises(CaptureError):
            validate_capture(out.getvalue())

    def test_session_returns_original_bytes(self):
        data = picture(fmt='JPEG')
        with patch('tools.glass_bench.urlopen', return_value=io.BytesIO(data)) as request:
            self.assertEqual(Session(18335).screenshot(), data)
        request.assert_called_once()

    def test_session_raises_without_retry(self):
        data = picture((1, 1))
        with patch('tools.glass_bench.urlopen', return_value=io.BytesIO(data)) as request:
            with self.assertRaisesRegex(CaptureError, 'Capture too small'):
                Session(18335).screenshot()
        request.assert_called_once()


if __name__ == '__main__':
    unittest.main()
