"""FR : Superposer la porte actuelle à E4, sans inventer de cote.
EN: Overlay the current door on E4 without inventing dimensions.
"""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw

from tools.airframe_geometry import HULL, interpolate
from tools.manual_overlay import similarity
from tools.parts_atlas import font, read_mesh
from tools.versioning import project_version

ROOT = Path(__file__).resolve().parents[1]


def survey(scan, output, mesh=None, label=None):
    """FR : Caler deux coins du seuil ; conserver une échelle uniforme.
    EN: Align two sill corners; retain a uniform scale.
    """
    output.mkdir(parents=True, exist_ok=True)
    mesh = mesh or ROOT / 'src/SW233/Models/sw233.ac'
    label = label or project_version()
    _, objects = read_mesh(mesh)
    # FR : E4 tourné de 90 degrés, nez à droite ; coordonnées du scan de 2000 px.
    # EN: E4 rotated clockwise, nose right; coordinates refer to the 2000 px scan.
    anchors = [(230, 910), (850, 935)]
    model = [(-x, -interpolate(HULL, x, 5)) for x in (2.49, 1.84)]
    factor, offset = similarity(model, anchors)

    def project(point):
        p = complex(-point[0], -point[2]) * factor + offset
        return p.real, p.imag

    original = Image.open(scan).convert('RGB')
    if original.size != (1546, 2000):
        raise ValueError('E4 scan must be 1546 x 2000 pixels / pixels requis')
    rotated = original.rotate(-90, expand=True)
    base = Image.new('RGB', (2000, 1800), 'white')
    base.paste(rotated, (0, 0))
    groups = ('vitrage-droit', 'contour-porte1')
    if 'porte-peau' in objects:
        groups += ('porte-peau',)
    for name in groups:
        if name not in objects:
            raise ValueError(f'Missing mesh group / Groupe absent: {name}')
    for language in ('fr', 'en'):
        overlay = Image.new('RGBA', base.size, (0, 0, 0, 0))
        pen = ImageDraw.Draw(overlay)
        for name in groups:
            for _, face in objects[name]:
                points = [project(p) for p in face]
                pen.polygon(points, fill=(0, 100, 210, 28), outline=(0, 100, 210, 100))
        # FR : Repères graphiques de charnières, pas positions cotées en mètres.
        # EN: Graphic hinge landmarks, not dimensioned positions in metres.
        for x, y in ((875, 940), (870, 1345)):
            pen.ellipse((x-12, y-12, x+12, y+12), outline=(170, 0, 150, 255), width=3)
        composed = Image.alpha_composite(base.convert('RGBA'), overlay).convert('RGB')
        sheet = Image.new('RGB', (1000, 1240), 'white')
        pen = ImageDraw.Draw(sheet)
        pen.text((20, 15), 'Porte actuelle sur E4' if language == 'fr' else
                 'Current door on E4', font=font(28), fill='black')
        crop = composed.crop((100, 120, 1080, 1680)).resize((675, 1075))
        sheet.paste(crop, (160, 65))
        lines = ([f'Bleu : modèle {label}. Noir : manuel.',
                  'Violet : charnières du dessin. Échelle graphique seulement.']
                 if language == 'fr' else
                 [f'Blue: {label} model. Black: manual drawing.',
                  'Purple: drawing hinges. Graphic scale only.'])
        for i, line in enumerate(lines):
            pen.text((20, 1150+i*30), line, font=font(21), fill='black')
        sheet.save(output/f'e4-door-{language}.png')
    report = dict(version_label=label, mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
                  scan_sha256=hashlib.sha256(scan.read_bytes()).hexdigest(),
                  source='Maintenance manual PDF 138, printed E4, metal door, serial 380 up',
                  model_sill_anchors=model, drawing_sill_anchors_px=anchors,
                  scale_rotation=[factor.real, factor.imag], offset=[offset.real, offset.imag],
                  groups=list(groups), limitations=[
                      'Exploded part illustration, not an orthographic dimensional drawing.',
                      'Two sill anchors only; other geometry is not fitted independently.',
                      'No opening angle or absolute door width inferred from E4.',
                      ('Separate lower skin; this projection shows the closed pose only.'
                       if 'porte-peau' in objects else
                       'Current contour is decorative; fuselage is not cut out.')])
    (output/'door-survey.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scan', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--mesh', type=Path)
    parser.add_argument('--label')
    args = parser.parse_args()
    print(json.dumps(survey(args.scan, args.output, args.mesh, args.label), indent=2))
