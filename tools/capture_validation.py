"""FR : Refuser une capture inutilisable avant son enregistrement comme preuve.
EN: Reject an unusable capture before it is saved as evidence.
"""

import io

from PIL import Image, UnidentifiedImageError

MIN_SIZE = (320, 180)
MAX_PIXELS = 16_777_216


class CaptureError(ValueError):
    """FR : Échec de capture, distinct d'un résultat visuel accepté.
    EN: Capture failure, distinct from an accepted visual result.
    """


def validate_capture(data):
    """FR : Vérifier décodage, taille et contenu non uniforme, sans modifier l'image.
    EN: Check decoding, size and non-uniform content without changing the image.

    FR : Le seuil exclut les vignettes ; il ne prouve pas le bon cadrage.
    EN: The threshold excludes thumbnails; it does not prove correct framing.
    """
    try:
        with Image.open(io.BytesIO(data)) as image:
            width, height = image.size
            if width < MIN_SIZE[0] or height < MIN_SIZE[1]:
                raise CaptureError(
                    f'Capture trop petite / Capture too small: {width} x {height}; '
                    'minimum 320 x 180')
            if width * height > MAX_PIXELS:
                raise CaptureError('Capture trop grande / Capture too large')
            if image.format not in ('JPEG', 'PNG'):
                raise CaptureError('Format non pris en charge / Unsupported capture format')
            image.verify()
        # FR : verify ne décode pas tous les pixels JPEG ; rouvrir et charger aussi.
        # EN: verify does not decode every JPEG pixel; reopen and load as well.
        with Image.open(io.BytesIO(data)) as image:
            image.load()
            # FR : Composer la transparence sur noir avant de mesurer le contenu visible.
            # EN: Composite transparency over black before measuring visible content.
            rgba = image.convert('RGBA')
            visible = Image.new('RGBA', rgba.size, (0, 0, 0, 255))
            visible.alpha_composite(rgba)
            if all(low == high for low, high in visible.convert('RGB').getextrema()):
                raise CaptureError('Capture uniforme / Uniform capture')
    except (UnidentifiedImageError, OSError, SyntaxError, Image.DecompressionBombError) as error:
        raise CaptureError(
            'Capture illisible ou tronquée / Unreadable or truncated capture') from error
    return {'width': width, 'height': height}
