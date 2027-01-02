"""FR : Relever ensemble terrain et contact pendant un essai physique.
EN: Record terrain and contact together during a physical run.
"""

import argparse
import csv
import io
import json
import math
import time
from pathlib import Path

from tools.capture_http import parse_capture_args
from tools.flightgear import execute
from tools.glass_bench import Session
from tools.slope_bench import mesh_lift

FIELDS = {
    "time_s": "/sim/time/elapsed-sec",
    "latitude": "/position/latitude-deg",
    "longitude": "/position/longitude-deg",
    "altitude_ft": "/position/altitude-ft",
    "pitch_deg": "/orientation/pitch-deg",
    "roll_deg": "/orientation/roll-deg",
    "speed_kt": "/velocities/groundspeed-kt",
    "wow": "/gear/gear/wow",
    "compression_ft": "/fdm/jsbsim/gear/unit/compression-ft",
    "offset_m": "/sim/sw233/gear/main-offset-m",
    "valid": "/sim/sw233/gear/terrain-valid",
    "mode": "/sim/sw233/gear/mode",
}
BASE = "/sim/sw233/rolling-bench/"


def script(seconds, speed_fps):
    """FR : Produire le relevé natif ; durée en secondes, impulsion en pieds/s.
    EN: Build native sampling; duration in seconds, impulse in feet/s.
    """
    if not math.isfinite(seconds) or not 1 <= seconds <= 60:
        raise ValueError("Duration must be between 1 and 60 seconds")
    if not math.isfinite(speed_fps) or not 0 <= speed_fps <= 30:
        raise ValueError("Impulse must be between 0 and 30 feet per second")
    # FR : Le signal de début d'image observe l'état de l'image terminée.
    # EN: The start-of-frame signal observes the completed frame's state.
    # FR : Lire toutes les propriétés dans le même rappel, sans corriger l'animation.
    # EN: Read every property in the same callback without correcting the animation.
    terms = [f'(getprop("{p}") == nil ? "" : getprop("{p}"))' for p in FIELDS.values()]
    terms += [f'(p == nil ? "" : p[{i}])' for i in range(3)]
    row = '~","~'.join(terms)
    return f'''
var rolling_bench = {{count:0, text:"", active:1,
    start:getprop("/sim/time/elapsed-sec"), impulse:0, listener:nil}};
var rolling_tick = func {{
    if (!rolling_bench.active) return;
    var now=getprop("/sim/time/elapsed-sec");

    var p=sw233_gear.plane(sw233_gear.ground_height(0,0),
        sw233_gear.ground_height(.25,0),sw233_gear.ground_height(-.25,0),
        sw233_gear.ground_height(0,.25),sw233_gear.ground_height(0,-.25));
    rolling_bench.text ~= {row} ~ "\\n";
    rolling_bench.count += 1;
    if (!rolling_bench.impulse and now-rolling_bench.start >= .5) {{
        rolling_bench.impulse=1;
        setprop("/velocities/uBody-fps",{speed_fps});
        setprop("/velocities/wBody-fps",0);
    }}
    if (now-rolling_bench.start >= {seconds}) {{
        rolling_bench.active=0;
        removelistener(rolling_bench.listener);
        setprop("{BASE}csv",rolling_bench.text);
        setprop("{BASE}done",1);
        setprop("/sim/freeze/master",1);setprop("/sim/freeze/clock",1);
    }}
}};
setprop("{BASE}done",0);
setprop("/sim/freeze/master",0);
setprop("/sim/freeze/clock",0);
rolling_bench.listener=setlistener("/sim/signals/frame",rolling_tick);
'''


def summarize(rows):
    """FR : Comparer les contacts mesurables aux sommets du pneu, en mètres.
    EN: Compare measurable contacts with tyre vertices, in metres.
    """
    if not rows:
        raise ValueError("No native samples")
    contact = [
        r
        for r in rows
        if r["wow"] == 1
        and all(r[k] is not None for k in ("height_m", "slope_x", "slope_y", "offset_m"))
    ]
    for r in contact:
        r["required_offset_m"] = mesh_lift(r["height_m"], r["slope_x"], r["slope_y"])
        r["residual_m"] = r["offset_m"] - r["required_offset_m"]
    return dict(
        samples=len(rows),
        measured_contact_samples=len(contact),
        airborne_samples=sum(r["wow"] == 0 for r in rows),
        fallback_samples=sum(r["mode"] == "fallback-flat" for r in rows),
        max_speed_kt=max((r["speed_kt"] for r in rows if r["speed_kt"] is not None), default=None),
        min_residual_m=min((r["residual_m"] for r in contact), default=None),
        max_residual_m=max((r["residual_m"] for r in contact), default=None),
    )


def record(port, output, seconds=15, speed_fps=8.4, capture_pid=None):
    """FR : Utiliser une session JSBSim dédiée ; laisser la scène en pause à la fin.
    EN: Use a dedicated JSBSim session; leave the scene paused when finished.
    """
    native_script = script(seconds, speed_fps)
    s = Session(port, capture_pid=capture_pid)
    if s.get("/sim/flight-model") != "jsb":
        raise ValueError("A dedicated JSBSim session is required")
    output.mkdir(parents=True, exist_ok=False)
    execute(native_script, port)
    deadline = time.monotonic() + seconds * 4 + 30
    while not s.get(BASE + "done"):
        if time.monotonic() > deadline:
            execute(
                'rolling_bench.active=0;removelistener(rolling_bench.listener);setprop("/sim/freeze/master",1);setprop("/sim/freeze/clock",1);',
                port,
            )
            raise TimeoutError("Native sampling did not finish")
        time.sleep(0.5)
    raw = s.get(BASE + "csv")
    keys = [*FIELDS, "height_m", "slope_x", "slope_y"]
    rows = []
    for values in csv.reader(io.StringIO(raw)):
        if len(values) != len(keys):
            raise ValueError(values)
        row = {k: (v if k == "mode" else float(v) if v else None) for k, v in zip(keys, values)}
        rows.append(row)
    report = dict(
        version=s.get("/sim/version/flightgear"),
        aircraft=s.get("/sim/aircraft-dir"),
        duration_requested_s=seconds,
        impulse_fps=speed_fps,
        impulse_time_s=0.5,
        sample_phase="start of frame, completed previous frame",
        summary=summarize(rows),
        samples=rows,
    )
    (output / "results.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    execute('setprop("/sim/current-view/view-number",1);', port)
    time.sleep(0.3)
    heading = 90 if rows[-1]["roll_deg"] < -5 else 270
    execute(
        f'setprop("/sim/current-view/heading-offset-deg",{heading});'
        'setprop("/sim/current-view/pitch-offset-deg",0);'
        'setprop("/sim/current-view/field-of-view",7);'
        'setprop("/sim/view[1]/config/target-z-offset-m",2.559214);'
        'setprop("/sim/view[1]/config/target-y-offset-m",-.6);',
        port,
    )
    time.sleep(0.5)
    (output / "fin.jpg").write_bytes(s.screenshot())
    return report["summary"]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--port", type=int, required=True)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--seconds", type=float, default=15)
    p.add_argument("--speed-fps", type=float, default=8.4)
    a = parse_capture_args(p)
    print(json.dumps(record(a.port, a.output, a.seconds, a.speed_fps), indent=2))
