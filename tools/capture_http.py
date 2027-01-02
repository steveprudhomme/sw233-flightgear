"""FR : Contrôler chaque capture héritée sans modifier les autres requêtes.
EN: Check each inherited capture without changing other requests.
"""

import json
import os
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import urlopen as raw_urlopen

if __package__:
    from .capture_window import CaptureWindowError, check_capture_window
else:
    from capture_window import CaptureWindowError, check_capture_window

CONTEXT = 'SW233_CAPTURE_CONTEXT'
SESSION_ID = '/sim/sw233/test-session-id'


def urlopen(url, *args, **kwargs):
    """FR : Lire le contexte à chaque image ; ne jamais mémoriser un état prêt.
    EN: Read context for each image; never cache a ready state.
    """
    target = urlsplit(url)
    context = os.environ.get(CONTEXT)
    if target.path != '/screenshot' or context is None:
        return raw_urlopen(url, *args, **kwargs)
    try:
        binding = json.loads(context)
        pid, port, sid = binding['pid'], binding['port'], binding['session_id']
        if (isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535
                or not isinstance(sid, str) or not sid):
            raise ValueError('Invalid binding')
    except (ValueError, KeyError, TypeError) as error:
        raise CaptureWindowError('Contexte invalide / Invalid context', {}) from error
    try:
        if (target.scheme != 'http' or target.hostname != '127.0.0.1'
                or target.port != port or target.username is not None):
            raise CaptureWindowError('Destination étrangère / Foreign destination', {'pid': pid})
        state = check_capture_window(pid)
        # FR : Le port peut être réutilisé ; vérifier aussi la séance avant l’image.
        # EN: A port can be reused; also verify the session before the image.
        with raw_urlopen(f'http://127.0.0.1:{port}/json{SESSION_ID}', timeout=10) as response:
            actual = json.load(response)['value']
        if actual != sid:
            raise CaptureWindowError('Séance étrangère / Foreign session', state)
    except (OSError, ValueError, KeyError, TypeError) as error:
        report = getattr(error, 'report', {'status': 'rejected', 'reason': str(error), 'pid': pid})
        # FR : Conserver tous les refus ; le lanceur fournit ce chemin privé à l’enfant.
        # EN: Retain every rejection; the launcher supplies this private path to its child.
        if binding.get('rejections'):
            with Path(binding['rejections']).open('a', encoding='utf-8') as stream:
                stream.write(json.dumps(report, ensure_ascii=False) + '\n')
        raise
    return raw_urlopen(url, *args, **kwargs)
