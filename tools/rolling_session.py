"""FR : Exécuter un essai isolé et fermer son simulateur, même après une erreur.
EN: Run an isolated test and close its simulator, including after failure.
"""

import argparse
import json
import socket
import subprocess
import time
from pathlib import Path

from tools.flightgear import execute
from tools.glass_bench import Session
from tools.rolling_bench import record


def run(executable, fg_root, aircraft, scenery, terrain, case, output, port=18200):
    """FR : Utiliser une rampe du manifeste ; limiter le relevé à trois secondes.
    EN: Use a manifest ramp; limit sampling to three seconds.
    """
    ramps = json.loads((scenery / "ramps.json").read_text(encoding="utf-8"))
    ramp = next(r for r in ramps if r["index"] == case)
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
    startup = None
    if hasattr(subprocess, "STARTUPINFO"):
        startup = subprocess.STARTUPINFO()
        startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startup.wShowWindow = 0
    with (output / "flightgear.log").open("w", encoding="utf-8") as log:
        process = subprocess.Popen(args, stdout=log, stderr=log, startupinfo=startup)
        try:
            session = Session(port)
            deadline = time.monotonic() + 90
            while True:
                if process.poll() is not None:
                    raise RuntimeError("FlightGear stopped during loading")
                try:
                    ready = session.get("/sim/sceneryloaded")
                    ready = ready and session.get("/sim/flight-model") == "jsb"
                    if ready:
                        break
                except (OSError, ValueError):
                    pass
                if time.monotonic() > deadline:
                    raise TimeoutError("FlightGear loading exceeded 90 seconds")
                time.sleep(1)
            execute(
                'setprop("/sim/current-view/view-number",1);setprop("/sim/menubar/visibility",0);',
                port,
            )
            time.sleep(2)
            # FR : Demander une image pour charger les objets proches avant les rayons.
            # EN: Request an image to page nearby objects before terrain rays.
            (output / "initial.jpg").write_bytes(session.screenshot())
            time.sleep(1)
            summary = record(port, output / "measure", seconds=3, speed_fps=8.4)
            (output / "case.json").write_text(json.dumps(ramp, indent=2) + "\n", encoding="utf-8")
            return summary
        finally:
            # FR : Arrêter seulement le processus créé ici, jamais toutes les fenêtres.
            # EN: Stop only the process created here, never every FlightGear window.
            process.terminate()
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait(timeout=5)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("executable", "fg-root", "aircraft", "scenery", "terrain", "output"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--case", type=int, choices=range(7), required=True)
    parser.add_argument("--port", type=int, default=18200)
    options = vars(parser.parse_args())
    print(json.dumps(run(**options), indent=2))
