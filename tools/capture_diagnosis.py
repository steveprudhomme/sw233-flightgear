"""FR : Sonder les captures HTTP sans masquer les réponses refusées.
EN: Probe HTTP captures without hiding rejected responses.
"""

import argparse
import ctypes
import hashlib
import io
import json
import socket
import subprocess
import time
from pathlib import Path
from urllib.request import urlopen
from uuid import uuid4

from PIL import Image

from tools.airframe_bench import BASE
from tools.capture_validation import CaptureError, validate_capture
from tools.flightgear import execute
from tools.glass_bench import Session
from tools.rolling_session import SESSION_ID, stop_owned

PROPERTIES = ('/sim/initialized', '/sim/sceneryloaded', '/sim/frame-number',
              '/sim/startup/xsize', '/sim/startup/ysize', '/sim/rendering/threading-model',
              '/sim/rendering/compositor', '/sim/current-view/view-number')


def snapshot(fg):
    """FR : Signaler une propriété absente sans interrompre les sondages.
    EN: Report a missing property without stopping probes.
    """
    result = {}
    for path in PROPERTIES:
        try:
            result[path] = fg.get(path)
        except (OSError, ValueError) as error:
            result[path] = {'unavailable': str(error)}
    return result


def window_state(pid):
    """FR : Lire les fenêtres du processus testé sans les déplacer ni les activer.
    EN: Read test-process windows without moving or activating them.
    """
    if not hasattr(ctypes, 'windll'):
        return {'unavailable': 'Windows only / Windows seulement'}
    from ctypes import wintypes
    user = ctypes.windll.user32
    windows = []
    callback_type = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    @callback_type
    def visit(handle, _):
        owner = wintypes.DWORD()
        user.GetWindowThreadProcessId(handle, ctypes.byref(owner))
        if owner.value == pid:
            rect = wintypes.RECT()
            user.GetClientRect(handle, ctypes.byref(rect))
            windows.append({'handle': handle, 'visible': bool(user.IsWindowVisible(handle)),
                            'minimized': bool(user.IsIconic(handle)),
                            'width': rect.right - rect.left, 'height': rect.bottom - rect.top})
        return True

    user.EnumWindows(visit, 0)
    return windows


def set_window_state(pid, minimize):
    """FR : Modifier seulement la fenêtre visible du processus créé pour cet essai.
    EN: Change only the visible window of the process created for this test.
    """
    windows = window_state(pid)
    if not isinstance(windows, list):
        raise RuntimeError('Windows required / Windows requis')
    visible = [w for w in windows if w['visible']]
    if len(visible) != 1:
        raise RuntimeError('Ambiguous test window / Fenêtre de test ambiguë')
    from ctypes import wintypes
    show = ctypes.windll.user32.ShowWindow
    show.argtypes = (wintypes.HWND, ctypes.c_int)
    show(visible[0]['handle'], 6 if minimize else 9)


def inspect_response(data):
    """FR : Garder la taille décodée même si le garde-fou refuse cette réponse.
    EN: Keep decoded dimensions even when the guard rejects this response.
    """
    result = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    try:
        with Image.open(io.BytesIO(data)) as image:
            result.update(width=image.width, height=image.height, format=image.format)
    except (OSError, ValueError):
        pass
    try:
        validate_capture(data)
        result['accepted'] = True
    except CaptureError as error:
        result.update(accepted=False, rejection=str(error))
    return result


def run(args):
    """FR : Respecter un calendrier fixe ; chaque réponse reste un résultat distinct.
    EN: Follow a fixed schedule; each response remains a separate result.
    """
    args.output.mkdir(parents=True, exist_ok=False)
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', args.port))
    sid = uuid4().hex
    command = [str(args.fgfs), f'--fg-root={args.fg_root}',
               f'--fg-aircraft={args.package / "Aircraft"}', f'--fg-scenery={args.scenery}',
               '--aircraft=sw233', '--fdm=null', '--in-air', '--altitude=6000', '--vc=60',
               '--geometry=1280x720', '--disable-sound', '--disable-real-weather-fetch',
               '--disable-terrasync', '--read-only', '--ignore-autosave',
               '--start-date-gmt=2026:06:21:16:45:00', f'--httpd={args.port}',
               f'--prop:{SESSION_ID}={sid}', '--log-level=debug', '--log-class=network']
    report = {'command': command, 'prepare_visuals': args.prepare_visuals,
              'window_cycle': args.window_cycle,
              'schedule_seconds': [0, 3, 10, 20],
              'samples': [], 'completed': False, 'all_accepted': False}
    process = None
    started = time.monotonic()
    try:
        with (args.output / 'flightgear.log').open('w', encoding='utf-8') as log:
            process = subprocess.Popen(command, stdout=log, stderr=log)
            fg = Session(args.port)
            deadline = time.monotonic() + 90
            while time.monotonic() < deadline:
                if process.poll() is not None:
                    raise RuntimeError('FlightGear stopped / FlightGear arrêté')
                try:
                    if fg.get('/sim/initialized') and fg.get('/sim/sceneryloaded'):
                        if fg.get(SESSION_ID) != sid:
                            raise RuntimeError('Foreign session / Séance étrangère')
                        break
                except (OSError, ValueError):
                    pass
                time.sleep(1)
            else:
                raise TimeoutError('Loading timeout / Chargement trop long')
            ready = time.monotonic()
            report['ready_seconds'] = round(ready - started, 3)
            report['version'] = fg.get('/sim/version/flightgear')
            if args.prepare_visuals:
                execute(''.join(f'setprop("{p}",{float(v)});' for p, v in BASE.items())
                        + 'setprop("/sim/freeze/master",1);', args.port)
            for delay in report['schedule_seconds']:
                time.sleep(max(0, ready + delay - time.monotonic()))
                action = 'none'
                if args.window_cycle and delay in (3, 10, 20):
                    set_window_state(process.pid, minimize=delay == 10)
                    action = 'minimize' if delay == 10 else 'restore'
                    time.sleep(1)
                for kind in ('jpg', 'png'):
                    sample = {'planned_seconds': delay, 'type': kind,
                              'window_action': action,
                              'elapsed_seconds': round(time.monotonic() - ready, 3),
                              'properties': snapshot(fg), 'windows': window_state(process.pid)}
                    begin = time.monotonic()
                    try:
                        with urlopen(f'{fg.base}/screenshot?type={kind}', timeout=20) as response:
                            data = response.read()
                            sample.update(status=response.status, headers=dict(response.headers),
                                          **inspect_response(data))
                        category = 'accepted' if sample['accepted'] else 'rejected'
                        folder = args.output / category
                        folder.mkdir(exist_ok=True)
                        # FR : Les réponses refusées sont des pièces d’enquête, pas des captures.
                        # EN: Rejected responses are investigation artifacts, not screenshots.
                        suffix = kind if sample['accepted'] else 'bin'
                        path = folder / f'{delay:02d}-{kind}.{suffix}'
                        path.write_bytes(data)
                        sample['file'] = path.relative_to(args.output).as_posix()
                    except (OSError, ValueError) as error:
                        sample.update(accepted=False, error=str(error))
                    sample['request_seconds'] = round(time.monotonic() - begin, 3)
                    sample['frame_after'] = fg.get('/sim/frame-number')
                    report['samples'].append(sample)
                    print(json.dumps(sample, ensure_ascii=False), flush=True)
            report['completed'] = True
            report['all_accepted'] = all(s['accepted'] for s in report['samples'])
    except Exception as error:
        report['error'] = str(error)
    finally:
        if process is not None:
            stop_owned(process)
        report['session_closed'] = process is None or process.poll() is not None
        (args.output / 'report.json').write_text(
            json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('fgfs', 'fg-root', 'package', 'scenery', 'output'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--port', type=int, default=18339)
    parser.add_argument('--prepare-visuals', action='store_true')
    parser.add_argument('--window-cycle', action='store_true')
    args = parser.parse_args()
    result = run(args)
    return 0 if result['completed'] and result['all_accepted'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
