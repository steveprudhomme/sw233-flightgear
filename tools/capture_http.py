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


def check_context(url, context):
    """FR : Vérifier le raccord sans demander d’image ni modifier le simulateur.
    EN: Check binding without requesting an image or changing the simulator.
    """
    target = urlsplit(url)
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
    return state


def urlopen(url, *args, owned_pid=None, **kwargs):
    """FR : Refuser une image sans raccord ; relire la fenêtre à chaque requête.
    EN: Reject an unbound image; reread window state for each request.
    """
    if urlsplit(url).path == '/screenshot':
        context = os.environ.get(CONTEXT)
        if context is not None:
            check_context(url, context)
        elif owned_pid is not None:
            # FR : Les lanceurs existants transmettent le processus qu’ils ont créé.
            # EN: Existing launchers pass the process they created.
            check_capture_window(owned_pid)
        else:
            raise CaptureWindowError(
                'Raccord requis : --capture-pid et --capture-session-id / '
                'Binding required: --capture-pid and --capture-session-id', {})
    return raw_urlopen(url, *args, **kwargs)


def parse_capture_args(parser):
    """FR : Contrôler la séance avant que la commande autonome change ses réglages.
    EN: Check the session before the standalone command changes its settings.
    """
    parser.add_argument('--capture-pid', type=int,
                        help='Processus FlightGear / FlightGear process ID')
    parser.add_argument('--capture-session-id',
                        help='Identifiant de séance attendu / Expected session identifier')
    parser.add_argument('--capture-rejections', type=Path,
                        help='Journal des refus / Rejection log')
    args = parser.parse_args()
    explicit = args.capture_pid is not None or args.capture_session_id is not None
    context = os.environ.get(CONTEXT)
    if context is not None and (explicit or args.capture_rejections is not None):
        parser.error('Contexte hérité non remplaçable / Cannot override inherited context')
    if context is None:
        if args.capture_pid is None or not args.capture_session_id:
            parser.error('--capture-pid et --capture-session-id requis / both options required')
        binding = {'pid': args.capture_pid, 'port': args.port,
                   'session_id': args.capture_session_id}
        if args.capture_rejections is not None:
            binding['rejections'] = str(args.capture_rejections)
        context = json.dumps(binding)
    check_context(f'http://127.0.0.1:{args.port}/screenshot', context)
    # FR : Seul l’environnement de cette commande est modifié, jamais celui du terminal parent.
    # EN: Only this command environment changes, never the parent terminal environment.
    os.environ[CONTEXT] = context
    return args
