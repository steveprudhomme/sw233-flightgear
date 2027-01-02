"""FR : Photographier les deux roues d'aile dans une séance immobile dédiée.
EN: Capture both wing-tip wheels in a dedicated static session.
"""

import argparse
import json
import time
from pathlib import Path

from tools.capture_http import parse_capture_args
from tools.flightgear import execute
from tools.glass_bench import Session

# FR : Centrer roue et support entre 0,407 et 0,897 m ; garder une marge verticale.
# EN: Center wheel and bracket between 0.407 and 0.897 m; retain vertical margin.
CAMERA = (9.007, 0.65, 2.50)
FIELD_OF_VIEW = 50


def capture(port, output):
    """FR : Utiliser le modèle de vol nul pour séparer dessin et contact physique.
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
        # FR : Viser la pièce, en axes de vue droite/haut/arrière.
        # EN: Place the camera near the component, using view axes right/up/aft.
        execute('setprop("/sim/current-view/view-number",0);', port)
        camera = [side * CAMERA[0], CAMERA[1], CAMERA[2]]
        for axis, value in zip('xyz', camera):
            session.put(f"/sim/current-view/{axis}-offset-m", value)
        heading = 270 if side < 0 else 90
        session.put("/sim/current-view/heading-offset-deg", heading)
        session.put("/sim/current-view/pitch-offset-deg", 0)
        session.put("/sim/current-view/roll-offset-deg", 0)
        session.put("/sim/current-view/field-of-view", FIELD_OF_VIEW)
        time.sleep(2)
        (output / f"roue-{side}.jpg").write_bytes(session.screenshot())
        rows.append(dict(side=side, heading=heading, pitch=0, roll=0,
                         camera=camera, field_of_view=FIELD_OF_VIEW))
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
