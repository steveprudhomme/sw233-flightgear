"""FR : Exécuter un essai isolé et fermer son simulateur, même après une erreur.
EN: Run an isolated test and close its simulator, including after failure.
"""

import argparse
import json
import socket
import subprocess
import time
from pathlib import Path
from uuid import uuid4

from tools.capture_window import CaptureWindowError, capture_startupinfo, check_capture_window
from tools.flightgear import execute
from tools.glass_bench import Session
from tools.rolling_bench import record

# FR : Identifiant propre à ce lancement, distinct de l’identifiant de l’appareil.
# EN: Identifier unique to this launch, separate from the aircraft identifier.
SESSION_ID = "/sim/sw233/test-session-id"


def stop_owned(process):
    """FR : Fermer seulement notre processus ; attendre sa fin pour libérer la mémoire.
    EN: Close only our process; wait for its exit to release resources.
    """
    if process.poll() is not None:
        return
    try:
        process.terminate()
    except ProcessLookupError:
        # FR : Le processus peut finir entre le contrôle et la demande d’arrêt.
        # EN: The process may exit between the check and the termination request.
        process.wait(timeout=5)
        return
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        # FR : Recours limité au processus créé ici si la fermeture normale échoue.
        # EN: Escalate only for the owned process if normal shutdown times out.
        try:
            process.kill()
        except ProcessLookupError:
            pass
        process.wait(timeout=5)


def run(executable, fg_root, aircraft, scenery, terrain, case, output, port=18200):
    """FR : Utiliser une rampe du manifeste ; limiter le relevé à trois secondes.
    EN: Use a manifest ramp; limit sampling to three seconds.
    """
    if isinstance(port, bool) or not isinstance(port, int) or not 1 <= port <= 65535:
        raise ValueError("Port must be an integer from 1 to 65535")
    ramps = json.loads((scenery / "ramps.json").read_text(encoding="utf-8"))
    ramp = next((r for r in ramps if r["index"] == case), None)
    if ramp is None:
        raise ValueError(f"Ramp not found: {case}")
    session_id = uuid4().hex
    # FR : Refuser un port occupé pour ne jamais commander une autre session.
    # EN: Reject an occupied port to avoid controlling another session.
    with socket.socket() as check:
        check.bind(("127.0.0.1", port))
    output.mkdir(parents=True, exist_ok=False)
    args = [
        str(executable),
        f"--fg-root={fg_root}",
        f"--fg-aircraft={aircraft}",
        f"--fg-scenery={scenery};{terrain}",
        "--aircraft=sw233",
        "--fdm=jsb",
        f"--prop:{SESSION_ID}={session_id}",
        f"--lat={ramp['latitude']}",
        f"--lon={ramp['longitude']}",
        "--altitude=203",
        "--heading=0",
        f"--pitch={-ramp['angle_x']}",
        f"--roll={-ramp['angle_y']}",
        "--in-air",
        "--vc=0",
        "--enable-freeze",
        "--start-date-gmt=2026:06:21:16:45:00",
        "--wind=0@0",
        "--disable-real-weather-fetch",
        "--disable-terrasync",
        "--geometry=1280x720",
        "--read-only",
        "--ignore-autosave",
        f"--httpd={port}",
    ]
    with (output / "flightgear.log").open("w", encoding="utf-8") as log:
        process = subprocess.Popen(args, stdout=log, stderr=log, startupinfo=capture_startupinfo())
        try:
            session = Session(port, capture_pid=process.pid)
            # FR : Le délai utilise une horloge monotone, insensible aux changements d’heure.
            # EN: Use a monotonic deadline, unaffected by wall-clock adjustments.
            deadline = time.monotonic() + 90
            while True:
                if process.poll() is not None:
                    raise RuntimeError("FlightGear stopped during loading")
                try:
                    ready = session.get("/sim/sceneryloaded")
                    ready = ready and session.get("/sim/initialized")
                    ready = ready and session.get("/sim/flight-model") == "jsb"
                    if ready:
                        # FR : Le port peut être repris après notre contrôle initial.
                        # EN: Another process may claim the port after our initial check.
                        if session.get(SESSION_ID) != session_id:
                            raise RuntimeError("Refusing a foreign FlightGear session")
                        break
                except (OSError, ValueError):
                    pass
                if time.monotonic() > deadline:
                    raise TimeoutError("FlightGear loading exceeded 90 seconds")
                time.sleep(1)
            # FR : Refuser avant la première image ; conserver le constat même en échec.
            # EN: Reject before the first image; preserve findings even after failure.
            try:
                window = check_capture_window(process.pid)
            except Exception as error:
                window = getattr(error, 'report', {'error': str(error)})
                (output / 'window-preflight.json').write_text(
                    json.dumps(window, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
                raise
            (output / 'window-preflight.json').write_text(
                json.dumps(window, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            execute(
                'setprop("/sim/current-view/view-number",1);setprop("/sim/menubar/visibility",0);',
                port,
            )
            time.sleep(2)
            # FR : Demander une image pour charger les objets proches avant les rayons.
            # EN: Request an image to page nearby objects before terrain rays.
            (output / "initial.jpg").write_bytes(session.screenshot())
            time.sleep(1)
            # FR : 8,4 pieds/seconde est une impulsion d’essai, pas une cote constructeur.
            # EN: 8.4 feet/second is a test impulse, not a manufacturer dimension.
            summary = record(port, output / "measure", seconds=3, speed_fps=8.4,
                             capture_pid=process.pid)
            (output / "case.json").write_text(json.dumps(ramp, indent=2) + "\n", encoding="utf-8")
            return summary
        except CaptureWindowError as error:
            (output / 'window-rejection.json').write_text(
                json.dumps(error.report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
            raise
        finally:
            # FR : Arrêter seulement le processus créé ici, jamais toutes les fenêtres.
            # EN: Stop only the process created here, never every FlightGear window.
            stop_owned(process)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("executable", "fg-root", "aircraft", "scenery", "terrain", "output"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--case", type=int, choices=range(7), required=True)
    parser.add_argument("--port", type=int, default=18200)
    options = vars(parser.parse_args())
    print(json.dumps(run(**options), indent=2))
