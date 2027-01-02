"""FR : Photographier les deux roues d'aile dans une sÃ©ance immobile dÃ©diÃ©e.
EN: Capture both wing-tip wheels in a dedicated static session.
"""

import argparse
import json
import time
from pathlib import Path

from tools.capture_http import parse_capture_args
from tools.flightgear import execute
from tools.glass_bench import Session


def capture(port, output):
    """FR : Utiliser le modÃ¨le de vol nul pour sÃ©parer dessin et contact physique.
    EN: Use null FDM to separate visual geometry from physical contact.
    """
    session = Session(port)
    if session.get("/sim/flight-model") != "null":
        raise ValueError("Dedicated null FDM session required")
    output.mkdir(parents=True, exist_ok=False)
    execute(
        'setprop("/sim/menubar/visibility",0);setprop("/sim/sw233/visuals/crew",0);'
        'setprop("/orientation/heading-deg",0);setprop("/orientation/pitch-deg",0);'
        'setprop("/orientation/roll-deg",0);',
        port,
    )
    rows = []
    for side in (-1, 1):
        # FR : Viser la piÃ¨ce, en axes de vue droite/haut/arriÃ¨re.
        # EN: Place the camera near the component, using view axes right/up/aft.
        execute('setprop("/sim/current-view/view-number",0);', port)
        session.put("/sim/current-view/x-offset-m", side * 8.507)
        session.put("/sim/current-view/y-offset-m", 0.73)
        session.put("/sim/current-view/z-offset-m", 2.50)
        heading = 270 if side < 0 else 90
        session.put("/sim/current-view/heading-offset-deg", heading)
        session.put("/sim/current-view/pitch-offset-deg", 0)
        session.put("/sim/current-view/field-of-view", 60)
        time.sleep(2)
        (output / f"roue-{side}.jpg").write_bytes(session.screenshot())
        rows.append(dict(side=side, heading=heading,
                         camera=[side * 8.507, 0.73, 2.5], field_of_view=60))
    (output / "views.json").write_text(
        json.dumps(
            dict(
                version=session.get("/sim/version/flightgear"),
                aircraft=session.get("/sim/aircraft-dir"),
                views=rows,
            ),
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parse_capture_args(parser)
    capture(args.port, args.output)
