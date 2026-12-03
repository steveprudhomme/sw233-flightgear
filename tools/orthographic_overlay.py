"""FR : Superposer les projections du maillage au dessin A1.
EN: Overlay orthographic mesh projections on the A1 drawing.
"""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from tools.manual_overlay import similarity
from tools.parts_atlas import font, read_mesh

ROOT = Path(__file__).resolve().parents[1]


def coordinates(point, view):
    """FR : Conserver les mêmes unités sur les deux axes.
    EN: Keep the same units on both axes.
    """
    x, y, z = point
    return (y, -x) if view == 'top' else (-y, -z)


def build(scan, mesh, output, version=None):
    version = version or (ROOT/'VERSION').read_text().strip()
    output.mkdir(parents=True, exist_ok=True)
    base = Image.open(scan).convert('RGBA')
    if base.size != (1855, 2400):
        raise ValueError('Expected archived A1 scan: 1855 x 2400')
    _, objects = read_mesh(mesh)
    groups = {
        'wing': ('aile-1', 'aile1'),
        'body': ('fuselage', 'raccord-arriere', 'derive', 'gouvernail-direction',
                 'empennage-1', 'empennage1', 'profondeur-1', 'profondeur1'),
        'glass': ('pare-brise', 'verriere', 'vitrage-gauche', 'vitrage-droit'),
        'controls': tuple(n for n in objects if n.startswith(('aerofrein', 'aileron'))),
        'gear': tuple(n for n in objects if n.startswith(('hauban', 'roue', 'patin'))),
    }
    colors = {'wing': (145, 80, 10), 'body': (200, 20, 90),
              'glass': (0, 100, 180), 'gear': (30, 120, 70),
              'controls': (120, 30, 200)}
    settings = {
        'top': {'target': [(207, 960), (1772, 967)], 'crop': (140, 330, 1810, 1210)},
        'front': {'target': [(574, 1264), (1359, 1255)], 'crop': (125, 1140, 1400, 1450)},
    }
    report = {'scan_sha256': hashlib.sha256(scan.read_bytes()).hexdigest(),
              'model_version': version,
              'mesh_sha256': hashlib.sha256(mesh.read_bytes()).hexdigest(),
              'scope': 'A1 outline diagnostic; no geometry changes; underside reference absent',
              'anchor_uncertainty_px': 4, 'views': {},
              'control_objects': list(groups['controls']),
              'control_note': ('Only existing mesh objects are drawn; '
                               'missing parts are not reconstructed')}
    for view, spec in settings.items():
        anchors = []
        for side in (-1, 1):
            points = {p for _, face in objects[f'aile{side}'] for p in face}
            tips = [p for p in points if abs(abs(p[1])-7.7724) < .0001]
            # FR : Bord avant en plan, sommet du profil en vue de face.
            # EN: Leading edge in plan, upper profile point in front view.
            anchor = (min(tips, key=lambda p: p[0]) if view == 'top'
                      else max(tips, key=lambda p: p[2]))
            anchors.append(coordinates(anchor, view))
        anchors.sort()
        if view == 'front':
            # FR : Aile tronquée : utiliser le centre et la demi-aile complète.
            # EN: The drawing's left wing is truncated; use the center and complete half-wing.
            root_points = {p for _, f in objects['aile1'] for p in f if abs(p[1]-.44)<.00001}
            center = (0, -max(p[2] for p in root_points))
            anchors = [center, anchors[1]]
        factor, shift = similarity(anchors, spec['target'])
        def xy(p):
            value = factor * complex(*coordinates(p, view)) + shift
            return value.real, value.imag
        overlay = base.copy()
        model = Image.new('RGBA', base.size, 'white')
        for group, names in groups.items():
            mask = Image.new('L', base.size)
            pen = ImageDraw.Draw(mask)
            for name in names:
                for _, face in objects[name]:
                    pen.polygon([xy(p) for p in face], fill=255)
            edge = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(3)),
                                       mask.filter(ImageFilter.MinFilter(3)))
            tint = Image.new('RGBA', base.size, colors[group]+(0,))
            tint.putalpha(mask.point(lambda v: round(v*.12)))
            line = Image.new('RGBA', base.size, colors[group]+(0,))
            line.putalpha(edge)
            overlay = Image.alpha_composite(Image.alpha_composite(overlay, tint), line)
            model = Image.alpha_composite(Image.alpha_composite(model, tint), line)
        for canvas in (overlay, model):
            pen = ImageDraw.Draw(canvas)
            for x, y in spec['target']:
                pen.line((x-8, y, x+8, y), fill='black', width=2)
                pen.line((x, y-8, x, y+8), fill='black', width=2)
        crop = spec['crop']
        for language in ('fr', 'en'):
            fr = language == 'fr'
            labels = ('Manuel A1', f'Maillage {version}', 'Superposition') if fr else (
                'A1 manual', f'{version} mesh', 'Overlay')
            w, h = crop[2]-crop[0], crop[3]-crop[1]
            sheet = Image.new('RGB', (w+40, 3*(h+40)+40), 'white')
            pen = ImageDraw.Draw(sheet)
            for i, (canvas, label) in enumerate(zip((base, model, overlay), labels)):
                y = 20+i*(h+40)
                pen.text((20, y), label, font=font(23), fill='black')
                sheet.paste(canvas.crop(crop).convert('RGB'), (20, y+30))
            sheet.save(output/f'a1-{view}-{language}.png')
        overlay.crop(crop).convert('RGB').save(output/f'a1-{view}-overlay.png')
        if view == 'top':
            # FR : Projection seule, sans prétendre disposer d’un plan de dessous.
            # EN: Projection only; no claim of an available underside drawing.
            from PIL import ImageOps
            underside = ImageOps.mirror(model.crop(crop).convert('RGB'))
            underside.save(output/'underside-model-only.png')
        report['views'][view] = {
            'source_anchors_m': anchors,
            'anchor_note': ('center and complete right half-wing; left cut excluded'
                            if view == 'front' else 'both complete wing tips'),
            'target_anchors_px': spec['target'],
            'scale_px_per_m': abs(factor), 'uncertainty_m': 4/abs(factor),
            'factor': [factor.real, factor.imag], 'shift': [shift.real, shift.imag],
        }
    (output/'a1-alignment.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scan', type=Path, required=True)
    parser.add_argument('--mesh', type=Path, default=ROOT/'src/SW233/Models/sw233.ac')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--version', default=None)
    args = parser.parse_args()
    print(json.dumps(build(args.scan, args.mesh, args.output, args.version), indent=2))
