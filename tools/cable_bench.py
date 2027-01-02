"""FR : Vérifier un câble natif au sol, puis fermer la séance FlightGear.
EN: Check a native cable on the ground, then close the FlightGear session.
"""

import argparse
import hashlib
import json
import socket
import subprocess
import time
from pathlib import Path
from uuid import uuid4

from tools.capture_window import capture_startupinfo, check_capture_window
from tools.flightgear import execute
from tools.glass_bench import VIEW, Session
from tools.rolling_session import SESSION_ID, stop_owned

PATHS = {
    'open': '/sim/hitches/winch/open',
    'rope': '/sim/hitches/winch/rope/exist',
    'force_lbs': '/fdm/jsbsim/external_reactions/sw233-winch/magnitude',
    'aerotow_force_lbs': '/fdm/jsbsim/external_reactions/sw233-aerotow/magnitude',
    'distance_m': '/sim/hitches/winch/tow/dist',
    'length_m': '/sim/hitches/winch/tow/length',
    'groundspeed_kt': '/velocities/groundspeed-kt',
    'agl_ft': '/position/altitude-agl-ft',
    'wow': '/gear/gear/wow',
    'status': '/sim/sw233/release/status',
}


def require(condition, message):
    """FR : Garder les vérifications actives même avec Python -O.
    EN: Keep checks active even with Python -O.
    """
    if not condition:
        raise RuntimeError(message)


def run(executable, fg_root, aircraft, scenery, output, port=18334, nose_view=False):
    """FR : Accrocher, tendre et larguer sans écrire dans les entrées de force.
    EN: Attach, tension and release without writing to force inputs.
    """
    if not 1 <= port <= 65535:
        raise ValueError('Port invalide / Invalid port')
    # FR : Refuser un port occupé et un dossier existant avant le lancement.
    # EN: Reject an occupied port and an existing folder before startup.
    with socket.socket() as check:
        check.bind(('127.0.0.1', port))
    output.mkdir(parents=True, exist_ok=False)
    sid = uuid4().hex
    args = [str(executable), f'--fg-root={fg_root}', f'--fg-aircraft={aircraft}',
            f'--fg-scenery={scenery}', '--aircraft=sw233', '--fdm=jsb',
            '--airport=CYJN', '--on-ground', '--start-date-gmt=2026:06:21:16:45:00',
            '--disable-real-weather-fetch', '--disable-terrasync', '--disable-sound',
            '--geometry=1280x720', '--read-only', '--ignore-autosave',
            f'--httpd={port}', f'--prop:{SESSION_ID}={sid}']
    report = {
        'scope_fr': 'Câble de treuil natif au sol ; aucune force injectée ; aucun vol qualifié.',
        'scope_en': 'Native ground winch cable; no injected force; no flight qualification.',
        'cases': [], 'frames': [], 'passed': False,
    }
    with (output / 'flightgear.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen(args, stdout=log, stderr=log, startupinfo=capture_startupinfo())
        try:
            fg = Session(port, capture_pid=process.pid)

            def command(code):
                execute(code, port)

            def read():
                return {name: fg.get(path) for name, path in PATHS.items()}

            def capture(name):
                data = fg.screenshot()
                (output / (name + '.jpg')).write_bytes(data)
                report['frames'].append({'image': name + '.jpg',
                                         'sha256': hashlib.sha256(data).hexdigest()})

            for _ in range(90):
                require(process.poll() is None, 'FlightGear arrêté / FlightGear stopped')
                try:
                    if fg.get('/sim/sceneryloaded') and fg.get(SESSION_ID) == sid:
                        break
                except (OSError, ValueError):
                    pass
                time.sleep(1)
            else:
                raise RuntimeError('Délai de lancement dépassé / Startup timed out')
            time.sleep(2)
            report['window_preflight'] = check_capture_window(process.pid)
            report['flightgear_version'] = fg.get('/sim/version/flightgear')
            report['aircraft_version'] = fg.get('/sim/aircraft-version')
            require(fg.get('/sim/aircraft') == 'sw233', 'Appareil inattendu / Unexpected aircraft')
            require(fg.get('/sim/sw233/release/available'),
                    'Largage indisponible / Release unavailable')
            for key, value in {'view-number': 1, 'heading-offset-deg': 145,
                               'pitch-offset-deg': 20, 'goal-heading-offset-deg': 145,
                               'goal-pitch-offset-deg': 20, 'field-of-view': 40}.items():
                fg.put(VIEW + key, value)
            if nose_view:
                # FR : Vue latérale du nez, axes caméra droite/haut/arrière.
                # EN: Nose side view, camera axes right/up/aft.
                fg.put('/sim/view[0]/config/limits/enabled', False)
                for key, value in {'view-number': 0, 'x-offset-m': -3,
                                   'y-offset-m': -.2, 'z-offset-m': .4,
                                   'heading-offset-deg': 270, 'pitch-offset-deg': 0,
                                   'field-of-view': 32}.items():
                    fg.put(VIEW + key, value)
            report['initial'] = read()
            require(report['initial']['wow'], 'Sol requis / Ground contact required')
            require(report['initial']['open'] and not report['initial']['rope'],
                    'Câble déjà présent / Cable already present')
            for seat in ('rear', 'front'):
                case = {'seat': seat, 'samples': []}
                report['cases'].append(case)
                command('towing.setWinchPositionAuto();')
                time.sleep(.3)
                case['attached'] = read()
                if nose_view:
                    # FR : Les deux repères doivent désigner le même point physique.
                    # EN: Both frames must identify the same physical point.
                    case['hitch_coordinates'] = {
                        device: {
                            'force_structural_m': [fg.get(
                                f'/fdm/jsbsim/external_reactions/sw233-{device}/'
                                f'location-{axis}-in') * .0254 for axis in 'xyz'],
                            'rope_local_m': [fg.get(
                                f'/sim/hitches/{device}/local-pos-{axis}') for axis in 'xyz'],
                        } for device in ('aerotow', 'winch')
                    }
                require(not case['attached']['open'] and case['attached']['rope'],
                        'Accrochage manquant / Attachment missing')
                capture(seat + '-attached')
                command('towing.runWinch();')
                started = time.monotonic()
                # FR : 20 secondes au maximum ; larguer dès que la force dépasse 10 lb.
                # EN: Limit to 20 seconds; release as soon as force exceeds 10 lb.
                while time.monotonic() - started < 20:
                    values = read()
                    values['elapsed_s'] = round(time.monotonic() - started, 3)
                    case['samples'].append(values)
                    require(not values['open'], 'Ouverture prématurée / Premature opening')
                    require(values['wow'], 'Le planeur a quitté le sol / Glider left the ground')
                    if values['force_lbs'] > 10:
                        break
                    time.sleep(.1)
                else:
                    raise RuntimeError('Traction absente / No calculated tension')
                command(f'setprop("/sim/sw233/cable-test-result",sw233_release.request("{seat}"));')
                case['released'] = read()
                require(fg.get('/sim/sw233/cable-test-result') == 1,
                        'Commande refusée / Command rejected')
                require(case['released']['open'] and case['released']['force_lbs'] == 0,
                        'Largage incomplet / Incomplete release')
                time.sleep(1)
                capture(seat + '-released')
                case['after_1s'] = read()
                require(case['after_1s']['open'] and case['after_1s']['force_lbs'] == 0,
                        'Traction revenue / Tension returned')
            time.sleep(3)
            report['final'] = read()
            report['passed'] = True
        except Exception as error:
            report['error'] = str(error)
            if hasattr(error, 'report'):
                report['window_preflight'] = error.report
            raise
        finally:
            stop_owned(process)
            report['session_closed'] = process.poll() is not None
            (output / 'report.json').write_text(
                json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('fgfs', 'fg-root', 'aircraft', 'scenery', 'output'):
        parser.add_argument('--' + flag, type=Path, required=True)
    parser.add_argument('--port', type=int, default=18334)
    parser.add_argument('--nose-view', action='store_true',
                        help='Vue du nez et repères / Nose view and coordinate frames')
    args = parser.parse_args()
    run(args.fgfs, args.fg_root, args.aircraft, args.scenery, args.output,
        args.port, args.nose_view)
    print('Câble vérifié, séance fermée / Cable checked, session closed')
