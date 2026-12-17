"""FR : Mesurer les écarts A1 sans déplacer les pièces du modèle.
EN: Measure A1 differences without moving model parts.
"""

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw

from tools.orthographic_overlay import build
from tools.parts_atlas import font, read_mesh

ROOT = Path(__file__).resolve().parents[1]


def audit(output):
    """FR : Garder le calage par extrémités d'aile et afficher les repères lus.
    EN: Keep wing-tip alignment and display manually selected landmarks.
    """
    mesh = ROOT / 'src/SW233/Models/sw233.ac'
    scan = ROOT / 'docs/images/lot66/manual-a1.png'
    alignment = build(scan, mesh, output)
    frame = alignment['views']['top']
    factor = complex(*frame['factor'])
    shift = complex(*frame['shift'])
    _, objects = read_mesh(mesh)

    def points(*names):
        return {p for name in names for _, face in objects[name] for p in face}

    hull = points('fuselage')
    tail = points('empennage-1', 'empennage1', 'profondeur-1', 'profondeur1')
    # FR : Repères graphiques estimés, pas des cotes constructeur.
    # EN: Estimated graphic landmarks, not manufacturer dimensions.
    landmarks = [
        ('nose', min(hull, key=lambda p: p[0]), (991, 1175)),
        ('tail-leading', (min(p[0] for p in tail), 0, .11), (996, 470)),
        ('tail-trailing', (max(p[0] for p in tail), 0, .11), (996, 379)),
    ]
    for side, target in ((-1, (641, 828)), (1, (1345, 831))):
        ring = [p for p in points(f'aile{side}') if abs(abs(p[1])-3.4417) < .0001]
        landmarks.append((f'wing-transition-{side}', max(ring, key=lambda p: p[0]), target))
    rows = []
    for name, point, target in landmarks:
        pixel = factor * complex(point[1], -point[0]) + shift
        target_local = (complex(*target)-shift)/factor
        rows.append(dict(name=name, model_xyz_m=point, scan_xy_px=target,
                         projected_xy_px=[pixel.real, pixel.imag],
                         target_x_m=-target_local.imag,
                         aft_correction_m=-target_local.imag-point[0]))
    report = dict(model_version=alignment['model_version'],
                  scan_sha256=alignment['scan_sha256'], mesh_sha256=alignment['mesh_sha256'],
                  picking_uncertainty_px=4, single_pick_uncertainty_m=4/abs(factor),
                  conservative_difference_uncertainty_m=8/abs(factor), landmarks=rows,
                  note=('Projection tool does not alter the input mesh. '
                        'Scan distortion is not estimated.'))
    (output/'measurements.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    for language in ('fr', 'en'):
        canvas = Image.open(output/'a1-top-overlay.png').convert('RGB')
        pen = ImageDraw.Draw(canvas)
        for row in rows:
            a = tuple(v-o for v, o in zip(row['projected_xy_px'], (140, 330)))
            b = tuple(v-o for v, o in zip(row['scan_xy_px'], (140, 330)))
            pen.line([a, b], fill='red', width=3)
            for p, color in ((a, 'red'), (b, 'green')):
                pen.ellipse((p[0]-5, p[1]-5, p[0]+5, p[1]+5), outline=color, width=2)
            pen.text((b[0]+12, b[1]+12), row['name'], font=font(18), fill='black')
        label = ('Rouge : modèle ; vert : repère du manuel. Projection du maillage.'
                 if language == 'fr' else 'Red: model; green: manual landmark. Mesh projection.')
        pen.rectangle((0, canvas.height-35, canvas.width, canvas.height), fill='white')
        pen.text((12, canvas.height-30), label, font=font(20), fill='black')
        canvas.save(output/f'audit-{language}.png')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    print(json.dumps(audit(parser.parse_args().output), indent=2))
