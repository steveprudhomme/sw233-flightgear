"""FR : Tester le câble aérien natif avec une cible artificielle au sol.
EN: Test the native aerotow cable with an artificial ground target.
"""

import argparse
import hashlib
import json
import math
import socket
import subprocess
import time
from pathlib import Path
from uuid import uuid4

from tools.cable_bench import require
from tools.capture_window import capture_startupinfo, check_capture_window
from tools.flightgear import execute
from tools.glass_bench import VIEW, Session
from tools.rolling_session import SESSION_ID, stop_owned

HITCH = '/sim/hitches/aerotow/'
FORCE = '/fdm/jsbsim/external_reactions/sw233-aerotow/'


def check_alignment(structural, local):
    """FR : Le repère natif inverse x et y ; tolérance de 0,01 mm.
    EN: The native frame reverses x and y; tolerance is 0.01 mm.
    """
    expected = [-structural[0], -structural[1], structural[2]]
    require(len(local) == 3 and all(
        math.isfinite(a) and math.isclose(a, b, rel_tol=0, abs_tol=1e-5)
        for a, b in zip(local, expected)),
        'Raccord incohérent / Inconsistent attachment')


def run(executable, fg_root, aircraft, scenery, output, port=18335):
    """FR : Déplacer une cible connue ; laisser FlightGear calculer la force.
    EN: Move a known target; let FlightGear calculate the force.
    """
    if not 1 <= port <= 65535:
        raise ValueError('Port invalide / Invalid port')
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
        'scope_fr': 'Cible artificielle dans ai/models ; calcul natif ; aucun vol remorqué.',
        'scope_en': 'Artificial ai/models target; native calculation; no tow flight.',
        'physical_keyboard_tested': False, 'cases': [], 'frames': [], 'passed': False,
    }
    with (output / 'flightgear.log').open('w', encoding='utf-8') as log:
        process = subprocess.Popen(args, stdout=log, stderr=log,
                                   startupinfo=capture_startupinfo())
        try:
            fg = Session(port, capture_pid=process.pid)

            def command(code):
                execute(code, port)

            def read():
                values = {key: fg.get(HITCH + path) for key, path in {
                    'open': 'open', 'rope': 'rope/exist', 'distance_m': 'tow/dist',
                    'length_m': 'tow/length', 'target': 'tow/connected-to-ai-or-mp-callsign',
                    'broken': 'broken', 'elastic_constant': 'tow/elastic-constant',
                    'break_force_n': 'tow/break-force',
                }.items()}
                values['force_lbs'] = fg.get(FORCE + 'magnitude')
                values['wow'] = fg.get('/gear/gear/wow')
                values['groundspeed_kt'] = fg.get('/velocities/groundspeed-kt')
                values['rope_local_m'] = [fg.get(HITCH + 'local-pos-' + x) for x in 'xyz']
                values['force_structural_m'] = [
                    fg.get(FORCE + 'location-' + x + '-in') * .0254 for x in 'xyz']
                return values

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
                raise RuntimeError('Délai dépassé / Startup timeout')
            time.sleep(2)
            report['window_preflight'] = check_capture_window(process.pid)
            report['flightgear_version'] = fg.get('/sim/version/flightgear')
            report['aircraft_version'] = fg.get('/sim/aircraft-version')
            report['native_module_sha256'] = hashlib.sha256(
                (fg_root / 'Nasal/towing/hitch.nas').read_bytes()).hexdigest()
            require(fg.get('/sim/sw233/release/available'), 'Largage absent / Release unavailable')
            require(fg.get('/gear/gear/wow'), 'Sol requis / Ground required')
            fg.put('/sim/view[0]/config/limits/enabled', False)
            for key, value in {'view-number': 0, 'x-offset-m': -3, 'y-offset-m': -.2,
                               'z-offset-m': .4, 'heading-offset-deg': 270,
                               'pitch-offset-deg': 0, 'field-of-view': 32}.items():
                fg.put(VIEW + key, value)
            # FR : Le script du raccourci est lu du simulateur, pas recopié ici.
            # EN: Read the shortcut script from the simulator instead of duplicating it.
            binding = fg.get('/input/keyboard/key[111]/binding/script')
            report['keyboard_binding'] = binding
            require(binding == 'sw233_release.request("rear");',
                    'Liaison clavier inattendue / Unexpected key binding')
            for seat in ('rear', 'front', 'keyboard-binding'):
                case = {'control': seat}
                report['cases'].append(case)
                # FR : Cible sans avion physique ni modèle de vol, jamais une force imposée.
                # EN: Target has no physical aircraft or flight model; never impose a force.
                command('''
                    var target = props.globals.getNode("ai/models/dragger[99]", 1);
                    target.getNode("id",1).setValue(81996);
                    target.getNode("valid",1).setValue(1);
                    target.getNode("callsign",1).setValue("SW233-TEST-FIXTURE");
                    var point = geo.aircraft_position().apply_course_distance(
                        getprop("orientation/heading-deg"), 50);
                    target.getNode("position/latitude-deg",1).setValue(point.lat());
                    target.getNode("position/longitude-deg",1).setValue(point.lon());
                    target.getNode("position/altitude-ft",1).setValue(point.alt()/0.3048);
                    target.getNode("orientation/pitch-deg",1).setValue(0);
                    target.getNode("orientation/roll-deg",1).setValue(0);
                    target.getNode("orientation/true-heading-deg",1).setValue(
                        getprop("orientation/heading-deg"));
                    target.getNode("sim/hitches/aerotow/local-pos-x",1).setValue(0);
                    target.getNode("sim/hitches/aerotow/local-pos-y",1).setValue(0);
                    target.getNode("sim/hitches/aerotow/local-pos-z",1).setValue(0);
                    target.getNode("sim/hitches/aerotow/tow/dist",1).setValue(-1);
                    setprop("sim/hitches/aerotow/tow/length",60);
                    towing.findBestAIObject();
                ''')
                time.sleep(1)
                case['attached'] = read()
                require(not case['attached']['open'] and case['attached']['rope'],
                        'Accrochage absent / Missing attachment')
                require(case['attached']['target'] == 'SW233-TEST-FIXTURE',
                        'Mauvaise cible / Wrong target')
                check_alignment(case['attached']['force_structural_m'],
                                case['attached']['rope_local_m'])
                capture(seat + '-attached')
                command('''
                    var point = geo.aircraft_position().apply_course_distance(
                        getprop("orientation/heading-deg"),60);
                    setprop("ai/models/dragger[99]/position/latitude-deg",point.lat());
                    setprop("ai/models/dragger[99]/position/longitude-deg",point.lon());
                ''')
                for _ in range(20):
                    case['tensioned'] = read()
                    require(case['tensioned']['wow'], 'Décollage inattendu / Unexpected liftoff')
                    require(not case['tensioned']['open'], 'Ouverture prématurée / Early release')
                    require(not case['tensioned']['broken'], 'Câble rompu / Broken rope')
                    if case['tensioned']['force_lbs'] > 10:
                        break
                    time.sleep(.1)
                else:
                    raise RuntimeError('Traction absente / No tension')
                command(binding if seat == 'keyboard-binding' else
                        f'sw233_release.request("{seat}");')
                case['released'] = read()
                require(case['released']['open'] and case['released']['force_lbs'] == 0,
                        'Largage incomplet / Incomplete release')
                time.sleep(1)
                capture(seat + '-released')
                case['after_1s'] = read()
                require(case['after_1s']['open'] and case['after_1s']['force_lbs'] == 0,
                        'Traction revenue / Tension returned')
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
    parser.add_argument('--port', type=int, default=18335)
    args = parser.parse_args()
    run(args.fgfs, args.fg_root, args.aircraft, args.scenery, args.output, args.port)
    print('Essai terminé, séance fermée / Test complete, session closed')
