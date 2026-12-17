"""FR : Mesurer les cotes et la réponse au roulis avant/après VIS-78.
EN: Measure dimensions and roll response before/after VIS-78.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

from tools.airframe_geometry import WING_SECTIONS
from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]


def dimensions():
    """FR : Comparer des cotes écrites ; ne pas mesurer les pixels du scan.
    EN: Compare written dimensions; do not measure scan pixels.
    """
    rows = []
    a, _, ca, _ = WING_SECTIONS[1]
    b, _, cb, _ = WING_SECTIONS[2]
    for station, width in ((162, 12.45), (296, 7.15)):
        y = station * .0254
        chord = ca + (cb-ca)*(y-a)/(b-a)
        rows.append({
            'station_in': station, 'station_m': y, 'width_in': width,
            'width_m': width*.0254, 'wing_chord_m': chord,
            'hinge_fraction_from_width': 1-width*.0254/chord,
            'width_at_77_5_percent_m': .225*chord,
            'width_rounding_difference_m': .225*chord-width*.0254,
        })
    area = (296-162)*(12.45+7.15)/144
    return {'source': 'Maintenance manual J1 and A2', 'ends': rows,
            'span_each_m': (296-162)*.0254,
            'total_area_from_rounded_widths_ft2': area,
            'total_area_written_ft2': 18.24,
            'area_difference_ft2': area-18.24,
            'travel_up_deg': 38, 'travel_down_deg': 18,
            'travel_tolerance_deg': 2,
            'assembly_note': 'J48 shows inboard and outboard assemblies on each side; '
                             'joint and hinge details need separate modelling.'}


def flight_response():
    """FR : Repartir du même vol plané pour chaque commande indépendante.
    EN: Restart from the same glide for each independent command.
    """
    from tools.glide import aircraft, trim_glide

    def snapshot(fdm):
        values = {
            'left_deg': math.degrees(fdm['fcs/left-aileron-pos-rad']),
            'right_deg': math.degrees(fdm['fcs/right-aileron-pos-rad']),
            'roll_coefficient': fdm['aero/sw233/Cl'],
            'yaw_coefficient': fdm['aero/sw233/Cn'],
            'roll_rate_deg_s': math.degrees(fdm['velocities/p-rad_sec']),
            'bank_deg': math.degrees(fdm['attitude/phi-rad']),
            'speed_kts': fdm['velocities/vc-kts'],
        }
        if not all(math.isfinite(v) for v in values.values()):
            raise ValueError('État non fini / Non-finite state')
        return values

    results = []
    for command in (-5, -1, -.2, 0, .2, 1, 5):
        fdm = aircraft()
        trim = trim_glide(fdm, speed=50, altitude=5000)
        fdm['fcs/aileron-cmd-norm'] = command
        if not fdm.run_ic():
            raise RuntimeError('Initialisation refusée / Initialization rejected')
        result = {'command': command, 'trim': trim,
                  'weight_lbs': fdm['inertia/weight-lbs'], 'initial': snapshot(fdm)}
        # FR : Deux secondes de commande tenue ; aucun pilote automatique.
        # EN: Hold the command for two seconds; no autopilot.
        for _ in range(240):
            if not fdm.run():
                raise RuntimeError('Simulation arrêtée / Simulation stopped')
            snapshot(fdm)
        result['after_2_seconds'] = snapshot(fdm)
        results.append(result)
    return results


def audit(include_flight=False):
    """FR : Identifier précisément les sources contrôlées.
    EN: Identify the checked sources precisely.
    """
    files = ('src/SW233/Models/sw233.ac', 'src/SW233/sw233.xml')
    _, objects = read_mesh(ROOT/files[0])
    result = {
        'version': (ROOT/'VERSION').read_text().strip(),
        'source_sha256': {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in files},
        'manual': dimensions(),
        'aileron_objects': sorted(n for n in objects if n.startswith('aileron')),
        'scope': 'Dimension cross-check and simulation diagnostic; '
                 'not an aircraft performance acceptance test.',
        'flight_response': flight_response() if include_flight else None,
    }
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--flight', action='store_true')
    args = parser.parse_args()
    report = audit(args.flight)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    print(args.output)
