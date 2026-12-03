"""FR : Tester le contact au sol ; comportement constructeur non validé.
EN: Test ground contact; manufacturer handling fidelity is not validated.
"""
import argparse
import json
import math
from pathlib import Path

import jsbsim

from tools.parts_atlas import read_mesh

ROOT = Path(__file__).resolve().parents[1]
# FR : Pas fixe de simulation ; les durées ne dépendent pas du temps réel.
# EN: Fixed simulation step; durations do not depend on wall-clock time.
HZ = 120
SETTLE_SECONDS = 60

FIELDS = ('position/h-agl-ft', 'attitude/theta-deg', 'attitude/phi-deg',
          'velocities/vg-fps', 'velocities/p-rad_sec', 'velocities/q-rad_sec',
          'velocities/r-rad_sec', 'inertia/cg-x-in', 'inertia/cg-y-in',
          'inertia/cg-z-in', 'gear/unit/compression-ft')


def load(directory):
    """FR : Charger une instance isolée avec un pas fixe de 1/120 seconde.
    EN: Load an isolated instance with a fixed 1/120 second step.
    """
    fdm = jsbsim.FGFDMExec(None)
    fdm.set_debug_level(0)
    fdm.set_aircraft_path(str(directory))
    if not fdm.load_model('sw233', False):
        raise RuntimeError('Cannot load ground-test aircraft')
    fdm.set_dt(1/HZ)
    return fdm


def sample(fdm):
    """FR : Lire un état fini ; conserver les unités des noms de propriétés.
    EN: Read a finite state; preserve the units in property names.
    """
    values = {p: fdm[p] for p in FIELDS}
    if not all(math.isfinite(v) for v in values.values()):
        raise RuntimeError('Non-finite ground state')
    return values


def run_case(directory, roll=1.0, speed=0.0, seconds=60):
    """FR : Stabiliser le planeur, puis observer son repos ou une impulsion.
    EN: Settle the glider, then observe rest or an initial speed impulse.

    FR : Roulis en degrés, vitesse en nœuds, durée après stabilisation en secondes.
    EN: Roll in degrees, speed in knots, duration after settling in seconds.
    """
    # FR : Refuser une entrée incohérente avant de charger le modèle physique.
    # EN: Reject inconsistent input before loading the physics model.
    if not all(math.isfinite(v) for v in (roll, speed, seconds)):
        raise ValueError('Ground inputs must be finite')
    if not -90 < roll < 90 or speed < 0 or seconds < 1:
        raise ValueError('Require -90 < roll < 90, speed >= 0 and seconds >= 1')
    fdm = load(directory)
    # FR : Conditions du banc, non cotes constructeur ; air calme, sans remorquage.
    # EN: Bench conditions, not manufacturer dimensions; still air, no towing.
    fdm['ic/h-agl-ft'] = 4.2
    fdm['ic/phi-deg'] = roll
    fdm['ic/vc-kts'] = 0
    if not fdm.run_ic():
        raise RuntimeError('Initial ground state rejected')
    for _ in range(SETTLE_SECONDS * HZ):
        if not fdm.run():
            raise RuntimeError('Settling failed')
    settled = sample(fdm)
    # FR : Appliquer la vitesse après stabilisation, en reprenant la pose calculée.
    # EN: Apply speed after settling, retaining the computed resting pose.
    if speed:
        fdm['ic/h-agl-ft'] = settled['position/h-agl-ft']
        fdm['ic/theta-deg'] = settled['attitude/theta-deg']
        fdm['ic/phi-deg'] = settled['attitude/phi-deg']
        fdm['ic/vc-kts'] = speed
        fdm['ic/gamma-deg'] = 0
        if not fdm.run_ic():
            raise RuntimeError('Rolling state rejected')
    history = [sample(fdm)]
    distance = 0.0
    for i in range(round(seconds*HZ)):
        if not fdm.run():
            raise RuntimeError('Ground run stopped')
        distance += fdm['velocities/vg-fps']/HZ*.3048
        if i % HZ == HZ - 1:
            history.append(sample(fdm))
    # FR : Garder aussi l’état final si la durée ne tombe pas sur une seconde entière.
    # EN: Also retain the final state when duration is not an integer second.
    if round(seconds*HZ) % HZ:
        history.append(sample(fdm))
    return dict(initial_roll_deg=roll, initial_speed_kts=speed, duration_s=seconds,
                distance_m=distance, settled=settled, samples=history,
                final=history[-1])


def mesh_clearance(state, mesh):
    """FR : Dégagement sur sol plat ; origine VRP=0, hauteur JSBSim au centrage.
    EN: Flat-ground clearance; VRP=0 origin, JSBSim height measured at the CG.

    FR : Retourner le plus bas sommet de chaque objet, en mètres au-dessus du sol.
    EN: Return the lowest vertex of each object, in metres above ground.
    """
    _, objects = read_mesh(mesh)
    # FR : Convertir le centrage des pouces vers les mètres du maillage.
    # EN: Convert CG inches to the mesh's metre units.
    cg = [state[f'inertia/cg-{axis}-in']*.0254 for axis in 'xyz']
    theta, phi = [math.radians(state[p]) for p in
                  ('attitude/theta-deg', 'attitude/phi-deg')]
    # FR : Projeter les axes arrière/droite/haut après tangage et roulis.
    # EN: Project aft/right/up axes after pitch and roll rotations.
    # FR : Cette mesure ignore les animations visuelles et les pentes du terrain.
    # EN: This measurement excludes visual animations and terrain slopes.
    def height(p):
        x, y, z = [p[i]-cg[i] for i in range(3)]
        return (state['position/h-agl-ft']*.3048-x*math.sin(theta)
                -y*math.sin(phi)*math.cos(theta)+z*math.cos(phi)*math.cos(theta))
    return {name: min(height(p) for _, face in faces for p in face)
            for name, faces in objects.items() if faces}


def audit(directory, mesh):
    """FR : Comparer les deux côtés, au repos et après une impulsion de 5 nœuds.
    EN: Compare both sides at rest and after a 5-knot initial speed impulse.
    """
    cases = [run_case(directory, roll, speed) for roll, speed in
             ((-1, 0), (1, 0), (-1, 5), (1, 5))]
    for case in cases:
        case['mesh_clearance_m'] = mesh_clearance(case['final'], mesh)
    return dict(jsbsim_version=jsbsim.__version__, dt_s=1/HZ,
                scope='Flat ground, still air, 970 lb; no tow force or pilot input',
                cases=cases)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--aircraft', type=Path, default=ROOT/'src/SW233')
    parser.add_argument('--mesh', type=Path, default=ROOT/'src/SW233/Models/sw233.ac')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    args.output.write_text(json.dumps(audit(args.aircraft, args.mesh), indent=2)+'\n',
                           encoding='utf-8')
