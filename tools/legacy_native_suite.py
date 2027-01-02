"""FR : Rejouer les anciens outils dans des séances FlightGear isolées.
EN: Replay legacy tools in isolated FlightGear sessions.
"""

import argparse
import hashlib
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from uuid import uuid4

from tools.airframe_bench import BASE
from tools.capture_http import CONTEXT
from tools.capture_validation import validate_capture
from tools.capture_window import capture_startupinfo, check_capture_window
from tools.flightgear import execute
from tools.glass_bench import Session
from tools.rolling_session import SESSION_ID, stop_owned

ROOT = Path(__file__).resolve().parents[1]
DIRECT = {'airspeed_bench', 'altimeter_bench', 'compass_bench', 'pressure_window_bench',
          'radio_bench', 'radio_tuning_bench', 'record_compass', 'record_variometer',
          'variometer_bench'}
GROUND = {'balance_native', 'elevator_bench', 'installation_bench', 'occupants_bench'}
FLIGHT = {'record_compass', 'record_variometer'}
OPTIONS = {'altimeter_bench': ['--pressure'], 'compass_bench': ['--seams']}
TOOLS = [Path(name).stem for name in json.loads(
    (ROOT / 'docs/images/lot119/inventory.json').read_text())
    if name not in ('airframe_bench.py', 'capture_preview.py')]


def run_case(args, name, suffix='', extra=()):
    """FR : Conserver l'échec et fermer uniquement notre simulateur et notre outil.
    EN: Preserve failures and close only our simulator and tool.
    """
    output = args.output / (name + suffix)
    output.mkdir(parents=True, exist_ok=False)
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', args.port))
    sid = uuid4().hex
    model = 'jsb' if name in GROUND | FLIGHT else 'null'
    command = [str(args.fgfs), f'--fg-root={args.fg_root}',
               f'--fg-aircraft={args.package / "Aircraft"}', f'--fg-scenery={args.scenery}',
               '--aircraft=sw233', f'--fdm={model}', '--airport=CYJN',
               '--geometry=1280x720', '--disable-sound', '--disable-real-weather-fetch',
               '--disable-terrasync', '--read-only', '--ignore-autosave',
               '--start-date-gmt=2026:06:21:16:45:00', '--wind=0@0',
               f'--httpd={args.port}', f'--prop:{SESSION_ID}={sid}']
    command += ['--on-ground'] if name in GROUND else ['--in-air', '--altitude=6000', '--vc=60']
    report = {'tool': name, 'passed': False, 'flight_model': model, 'images': [],
              'scope_fr': 'Exécution native de l’outil ; fidélité du modèle non certifiée.',
              'scope_en': 'Native tool execution; model fidelity not certified.'}
    process = child = None
    start = time.monotonic()
    print('START ' + name + suffix, flush=True)
    try:
        with (output / 'flightgear.log').open('w', encoding='utf-8') as fglog:
            process = subprocess.Popen(command, stdout=fglog, stderr=fglog,
                                       startupinfo=capture_startupinfo())
            fg = Session(args.port)
            for _ in range(90):
                if process.poll() is not None:
                    raise RuntimeError('FlightGear arrêté / FlightGear stopped')
                try:
                    if fg.get('/sim/sceneryloaded') and fg.get('/sim/initialized'):
                        if fg.get(SESSION_ID) != sid:
                            raise RuntimeError('Séance étrangère / Foreign session')
                        break
                except (OSError, ValueError):
                    pass
                time.sleep(1)
            else:
                raise TimeoutError('Chargement trop long / Loading timeout')
            report['flightgear_version'] = fg.get('/sim/version/flightgear')
            report['aircraft_version'] = fg.get('/sim/aircraft-version')
            if model == 'null':
                # FR : Ces valeurs pilotent l'affichage ; elles ne simulent pas la physique.
                # EN: These values drive display; they do not simulate physics.
                execute(''.join(f'setprop("{p}",{float(v)});' for p, v in BASE.items())
                        + 'setprop("/sim/freeze/master",1);', args.port)
            time.sleep(3)
            report['window_preflight'] = check_capture_window(process.pid)
            tool = ([sys.executable, str(ROOT / 'tools' / (name + '.py'))]
                    if name in DIRECT else [sys.executable, '-m', 'tools.' + name])
            if name == 'installation_bench':
                tool.append(str(args.package))
            tool += [str(output / 'captures'), '--port', str(args.port),
                     *OPTIONS.get(name, []), *extra]
            report['command'] = tool
            # FR : Limiter le contexte à l’enfant ; ne pas toucher à os.environ.
            # EN: Scope context to the child; do not change os.environ.
            context = {'pid': process.pid, 'port': args.port, 'session_id': sid,
                       'rejections': str((output / 'window-rejections.jsonl').resolve())}
            environment = {**os.environ, CONTEXT: json.dumps(context)}
            report['capture_context'] = context
            with (output / 'tool.log').open('w', encoding='utf-8') as log:
                child = subprocess.Popen(tool, cwd=ROOT, stdout=log, stderr=log, env=environment)
                code = child.wait(timeout=600)
                report['exit_code'] = code
                if code:
                    raise RuntimeError('Échec de l’outil / Tool failed; see tool.log')
            for image in sorted((output / 'captures').rglob('*')):
                if image.suffix.lower() not in ('.jpg', '.png'):
                    continue
                data = image.read_bytes()
                report['images'].append({'file': image.relative_to(output).as_posix(),
                                         **validate_capture(data),
                                         'sha256': hashlib.sha256(data).hexdigest()})
            if not report['images']:
                raise RuntimeError('Aucune image / No images')
            report['passed'] = True
    except Exception as error:
        report['error'] = str(error)
        if hasattr(error, 'report'):
            report['window_preflight'] = error.report
    finally:
        if child is not None:
            stop_owned(child)
        if process is not None:
            stop_owned(process)
        report['session_closed'] = process is None or process.poll() is not None
        report['seconds'] = round(time.monotonic() - start, 2)
        (output / 'report.json').write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(f'END {name}{suffix}: passed={report["passed"]}, '
          f'images={len(report["images"])}, closed={report["session_closed"]}', flush=True)
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ('fgfs', 'fg-root', 'package', 'scenery', 'output'):
        parser.add_argument('--' + flag, type=Path, required=True)
    parser.add_argument('--port', type=int, default=18337)
    parser.add_argument('--only', nargs='+', choices=TOOLS)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    results = []
    for name in args.only or TOOLS:
        results.append(run_case(args, name))
        if name in ('pressure_window_bench', 'variometer_bench'):
            results.append(run_case(args, name, '-oblique', ['--oblique']))
        (args.output / 'summary.json').write_text(
            json.dumps([{'tool': r['tool'], 'passed': r['passed'],
                         'session_closed': r['session_closed'], 'images': len(r['images'])}
                        for r in results], indent=2) + '\n', encoding='utf-8')
    return 0 if all(r['passed'] for r in results) else 1


if __name__ == '__main__':
    sys.exit(main())
