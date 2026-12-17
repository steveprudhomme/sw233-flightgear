"""FR : Comparer le raccord avant à deux repères graphiques, sans créer de cote.
EN: Compare the front junction with two graphic landmarks, without creating dimensions.
"""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw

from tools.manual_overlay import similarity
from tools.parts_atlas import font, read_mesh

ROOT = Path(__file__).resolve().parents[1]


def junction(mesh):
    _, objects = read_mesh(mesh)
    glass = {p for _, face in objects['pare-brise'] for p in face}
    body = {p for _, face in objects['fuselage'] for p in face}
    return sorted((p for p in glass & body if p[0] < 1.1 and p[2] >= .28-1e-5),
                  key=lambda p: p[1])


def survey(before, output):
    output.mkdir(parents=True, exist_ok=True)
    after = ROOT/'src/SW233/Models/sw233.ac'
    transforms = {
        'E15': (similarity([(.95, -.28), (1.84, -.22599)],
                           [(280, 1468), (973, 1468)]), 1, complex(257, 1354), 8),
        'photo': (similarity([(-.95, -.28), (-1.84, -.22599)],
                             [(398, 123), (271, 136)]), -1, complex(400, 102), 3),
    }
    report = {'method': 'Same two sill anchors before and after; uniform scale and rotation.',
              'limitation': 'Graphic estimates only. Photo perspective is not corrected.',
              'photo_source': 'details-lot-02/verriere-bombe-annote.png', 'models': {}}
    arcs = {}
    for label, mesh in (('before', before), ('after', after)):
        arc = junction(mesh)
        crown = max(arc, key=lambda p: p[2])
        observations = {}
        for name, ((factor, offset), direction, target, margin) in transforms.items():
            point = complex(direction*crown[0], -crown[2])*factor+offset
            observations[name] = dict(projected_px=[point.real, point.imag],
                                      target_px=[target.real, target.imag],
                                      distance_px=abs(point-target), reading_margin_px=margin)
        report['models'][label] = dict(mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
                                       common_vertices=len(arc), front_crown_xyz_m=crown,
                                       observations=observations)
        (factor, offset), _, _, _ = transforms['E15']
        arcs[label] = [complex(p[0], -p[2])*factor+offset for p in arc]
    scan = Image.open(ROOT/'docs/images/lot81/manual-e15.png').convert('RGB')
    for lang in ('fr', 'en'):
        image = scan.copy()
        pen = ImageDraw.Draw(image)
        for label, color in (('before', '#b02525'), ('after', '#006fb0')):
            pen.line([(p.real, p.imag) for p in arcs[label]], fill=color, width=2)
        pen.ellipse((253, 1350, 261, 1358), outline='#a000b0', width=2)
        sheet = Image.new('RGB', (620, 800), 'white')
        pen = ImageDraw.Draw(sheet)
        pen.text((20, 15), 'Bord avant sur E15' if lang == 'fr' else 'Front rim on E15',
                 font=font(27), fill='black')
        sheet.paste(image.crop((180, 1290, 380, 1520)).resize((600, 690)), (10, 60))
        pen.text((20, 760), 'Rouge : avant. Bleu : après.' if lang == 'fr' else
                 'Red: before. Blue: after.', font=font(21), fill='black')
        sheet.save(output/f'front-rim-{lang}.png')
    (output/'front-rim.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--before', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(survey(args.before, args.output), indent=2))
