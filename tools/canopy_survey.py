"""FR : Comparer la forme de la verrière à E15, sans inventer de cote.
EN: Compare the canopy shape with E15, without inventing a dimension.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from tools.manual_overlay import project, similarity
from tools.parts_atlas import bounds, font, read_mesh

ROOT = Path(__file__).resolve().parents[1]
# FR : Coins inférieurs du cadre sur E15 ; repères graphiques, non cotés.
# EN: Lower frame corners on E15; graphic anchors, not dimensioned points.
DRAWING_ANCHORS = ((280, 1468), (973, 1468))
ANCHOR_STATIONS = (.95, 1.84)


def survey(output, include_frame=False):
    """FR : Publier une comparaison de proportions et les bornes du modèle.
    EN: Publish a proportion comparison and model extents.
    """
    output.mkdir(parents=True, exist_ok=True)
    mesh = ROOT/'src/SW233/Models/sw233.ac'
    scan = ROOT/'docs/images/lot81/manual-e15.png'
    _, objects = read_mesh(mesh)
    base = Image.open(scan).convert('RGB')
    if base.size != (1237, 1600):
        raise ValueError('Scan E15 inattendu / Unexpected E15 scan size')
    points = {p for _, face in objects['pare-brise'] for p in face}
    corners = [min((p for p in points if abs(p[0]-x) < 1e-6), key=lambda p: p[2])
               for x in ANCHOR_STATIONS]
    anchors = [(p[0], -p[2]) for p in corners]
    factor, shift = similarity(anchors, DRAWING_ANCHORS)
    # FR : Une seule échelle et une rotation ; aucune déformation indépendante.
    # EN: One scale and one rotation; no independent axis distortion.
    mask = Image.new('L', base.size)
    pen = ImageDraw.Draw(mask)
    for _, face in objects['pare-brise']:
        pen.polygon([project(p, factor, shift) for p in face], fill=255)
    edge = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(3)),
                               mask.filter(ImageFilter.MinFilter(3)))
    tint = Image.new('RGBA', base.size, (0, 110, 190, 0))
    tint.putalpha(mask.point(lambda value: round(value*.14)))
    overlay = Image.alpha_composite(base.convert('RGBA'), tint)
    line = Image.new('RGBA', base.size, (0, 110, 190, 0))
    line.putalpha(edge)
    overlay = Image.alpha_composite(overlay, line).convert('RGB')
    pen = ImageDraw.Draw(overlay)
    if include_frame:
        # FR : Ajouter le cadre mobile en brun ; garder le même calage du vitrage.
        # EN: Add the moving frame in brown; retain the same glazing alignment.
        for _, face in objects['cadre-mobile']:
            pen.polygon([project(p, factor, shift) for p in face], fill=(160, 75, 10))
    for x, y in DRAWING_ANCHORS:
        pen.ellipse((x-5, y-5, x+5, y+5), outline=(170, 0, 40), width=2)
    crop = (180, 980, 1140, 1510)
    for lang in ('fr', 'en'):
        fr = lang == 'fr'
        sheet = Image.new('RGB', (1020, 1220), 'white')
        pen = ImageDraw.Draw(sheet)
        title = 'E15 : proportions, pas dimensions' if fr else 'E15: proportions, not dimensions'
        pen.text((30, 15), title, font=font(26), fill='black')
        version = (ROOT/'VERSION').read_text().strip()
        for i, (canvas, label) in enumerate(((base, 'E15'), (overlay, 'E15 + '+version))):
            y = 60+i*565
            pen.text((30, y), label, font=font(20), fill='black')
            sheet.paste(canvas.crop(crop), (30, y+28))
        note = ('Bleu : vitrage mobile. Rouge : deux coins utilisés pour le calage.' if fr else
                'Blue: moving glazing. Red: two corners used for alignment.')
        if include_frame:
            note = ('Bleu : vitrage. Brun : cadre mobile. Rouge : repères de calage.' if fr else
                    'Blue: glazing. Brown: moving frame. Red: alignment anchors.')
        pen.text((30, 1190), note, font=font(17), fill='black')
        sheet.save(output/f'e15-canopy-{lang}.png')
    names = ('pare-brise', 'verriere', 'vitrage-gauche', 'vitrage-droit',
             'dossier-arriere-moule', 'sieges', 'hauban-1', 'hauban1')
    extents = {name: bounds(objects[name]) for name in names}
    crown = max(points, key=lambda p: p[2])
    report = dict(
        version=(ROOT/'VERSION').read_text().strip(), moving_frame_included=include_frame,
        mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
        scan_sha256=hashlib.sha256(scan.read_bytes()).hexdigest(),
        printed_page='E15', pdf_page=149,
        model_anchors_x_minus_z=anchors, graphic_anchors_px=DRAWING_ANCHORS,
        scale_px_per_model_m=abs(factor),
        rotation_deg=math.degrees(math.atan2(factor.imag, factor.real)),
        bounds_xyz_m=extents, moving_glass_highest_vertex_xyz_m=crown,
        limitations=[
            'E15 has no external canopy dimensions; scale comes from current model corners.',
            'This alignment compares shape only and cannot validate absolute length or height.',
            'E15 outlines include frame and glass; the blue union includes glazing only.',
            'Illustrated hardware can obscure the glass curve; no automatic error score.',
            'Static projected geometry; no crew or opening collision validation.',
        ])
    (output/'canopy-survey.json').write_text(
        json.dumps(report, indent=2)+'\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--frame', action='store_true')
    args = parser.parse_args()
    print(json.dumps(survey(args.output, args.frame), indent=2))
