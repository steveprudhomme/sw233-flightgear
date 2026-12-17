"""FR : Comparer cinq largeurs du nez au dessin A1.
EN: Compare five nose widths with drawing A1.
"""
import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw

from tools.orthographic_overlay import build
from tools.parts_atlas import font, read_mesh

ROOT = Path(__file__).resolve().parents[1]
# FR : Bords externes du trait, pointÃ©s sur le scan A1 archivÃ©.
# EN: Outer stroke edges selected on the archived A1 scan.
SECTIONS = ((1095, 955, 1027), (1110, 956, 1026), (1125, 957, 1025),
            (1140, 961, 1021), (1155, 967, 1015))


def section_width(faces, x):
    """FR : Couper les arÃªtes exportÃ©es par un plan transversal.
    EN: Intersect exported edges with a transverse plane.
    """
    values = []
    for _, face in faces:
        for p, q in zip(face, face[1:]+face[:1]):
            if min(p[0], q[0]) <= x <= max(p[0], q[0]) and abs(q[0]-p[0]) > 1e-9:
                t = (x-p[0])/(q[0]-p[0])
                values.append(p[1]+t*(q[1]-p[1]))
    if not values:
        raise ValueError('Section absente / Missing section')
    return min(values), max(values)


def audit(output):
    alignment = build(ROOT/'docs/images/lot66/manual-a1.png',
                      ROOT/'src/SW233/Models/sw233.ac', output)
    frame = alignment['views']['top']
    factor, shift = complex(*frame['factor']), complex(*frame['shift'])
    _, objects = read_mesh(ROOT/'src/SW233/Models/sw233.ac')
    rows = []
    for v, left, right in SECTIONS:
        x = -((complex((left+right)/2, v)-shift)/factor).imag
        low, high = section_width(objects['fuselage'], x)
        width = (right-left)/abs(factor)
        rows.append(dict(scan_row_px=v, scan_edges_px=[left, right], x_m=x,
                         scan_width_m=width, mesh_width_m=high-low,
                         excess_width_m=high-low-width))
    report = dict(version=alignment['model_version'], mesh_sha256=alignment['mesh_sha256'],
                  scan_sha256=alignment['scan_sha256'], sections=rows,
                  width_reading_margin_m=8/abs(factor),
                  limitation='Graphic widths, not manufacturer dimensions; '
                             'scan distortion unknown.')
    (output/'nose-widths.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    for lang in ('fr', 'en'):
        im = Image.open(output/'a1-top-overlay.png').convert('RGB')
        pen = ImageDraw.Draw(im)
        for v, left, right in SECTIONS:
            pen.line((left-140, v-330, right-140, v-330), fill='green', width=1)
        crop = im.crop((790, 640, 920, 855)).resize((520, 860))
        canvas = Image.new('RGB', (700, 930), 'white')
        canvas.paste(crop, (90, 50))
        title = 'Largeurs du nez : A1 et maillage' if lang == 'fr' else 'Nose widths: A1 and mesh'
        ImageDraw.Draw(canvas).text((20, 15), title, font=font(24), fill='black')
        canvas.save(output/f'nose-{lang}.png')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    print(json.dumps(audit(parser.parse_args().output), indent=2))
