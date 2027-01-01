"""FR : Rejouer l’essai archivé ; adapter les chemins locaux avant utilisation.
EN: Replay the archived test; adapt local paths before use.
"""

import json
import socket
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, "D:/SW233-work/vis107/repo")
from tools import airframe_bench, capture_preview
from tools.flightgear import execute
from tools.glass_bench import Session
from tools.rolling_session import stop_owned

out = Path(sys.argv[1])
out.mkdir(parents=True, exist_ok=False)
port = 18336
with socket.socket() as sock:
    sock.bind(("127.0.0.1", port))
args = [
    "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe",
    "--fg-root=C:/Users/steve/FlightGear/Downloads/fgdata_2024_1",
    "--fg-aircraft=D:/SW233-work/vis116/package/Aircraft",
    "--fg-scenery=C:/Users/steve/FlightGear/Downloads/TerraSync",
    "--aircraft=sw233",
    "--fdm=null",
    "--airport=CYJN",
    "--altitude=5000",
    "--in-air",
    "--enable-freeze",
    "--geometry=1280x720",
    "--disable-sound",
    "--disable-real-weather-fetch",
    "--disable-terrasync",
    "--read-only",
    "--ignore-autosave",
    f"--httpd={port}",
    "--start-date-gmt=2026:06:21:16:45:00",
]
report = {
    "passed": False,
    "tools": ["capture_preview", "airframe_bench"],
    "scope_fr": "Scène statique ; contrôle des captures, aucun vol.",
    "scope_en": "Static scene; capture validation, no flight.",
}
with (out / "flightgear.log").open("w") as log:
    process = subprocess.Popen(args, stdout=log, stderr=log)
    try:
        fg = Session(port)
        for _ in range(90):
            try:
                if fg.get("/sim/sceneryloaded"):
                    break
            except (OSError, ValueError):
                pass
            time.sleep(1)
        else:
            raise TimeoutError("FlightGear loading")
        time.sleep(3)
        report["version"] = fg.get("/sim/version/flightgear")
        execute('setprop("/sim/freeze/master",1);', port)
        capture_preview.capture(out / "jpeg", port)
        execute(
            "".join(f'setprop("{p}",{float(v)});' for p, v in airframe_bench.BASE.items()), port
        )
        airframe_bench.capture(out / "png", port)
        report["passed"] = True
    except Exception as error:
        report["error"] = str(error)
        raise
    finally:
        # FR : Fermer seulement la séance créée par ce script.
        # EN: Close only the session created by this script.
        stop_owned(process)
        report["session_closed"] = process.poll() is not None
        (out / "report.json").write_text(
            json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
        )
