"""FR : Situer le dossier et les occupants exportés sur A12.
EN: Locate the exported backrest and occupants on A12.
"""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from tools.manual_overlay import project, similarity
from tools.parts_atlas import bounds, font, read_mesh


def survey(aircraft, scan, output):
    """FR : Garder les repères des roues et une seule échelle.
    EN: Retain wheel anchors and a single scale.
    """
    output.mkdir(parents=True, exist_ok=True)
    mesh = aircraft / 'Models/sw233.ac'
    crew = aircraft / 'Models/crew.ac'
    _, objects = read_mesh(mesh)
    _, people = read_mesh(crew)
    base = Image.open(scan).convert('RGBA')
    if base.size != (1082, 1400):
        raise ValueError('A12 scan must be 1082 x 1400 pixels')
    centres = []
    for name in ('roue', 'roulette'):
        extent = bounds(objects[name])
        centres.append((sum(extent[0])/2, -sum(extent[2])/2))
    anchors = [(367, 1044), (917, 975)]
    factor, shift = similarity(centres, anchors)
    groups = {
        'glass': [face for name in ('pare-brise', 'verriere', 'vitrage-gauche',
                                  'vitrage-droit', 'raccord-vitre-droit')
                  for face in objects[name]],
        'backrest': objects['dossier-arriere-moule'],
        'seats': objects['sieges'],
        'struts': objects['hauban-1'] + objects['hauban1'],
        'front': people['front-body-fine'] + people['front-head-fine'],
        'rear': people['rear-body-fine'] + people['rear-head-fine'],
    }
    colors = {'glass': '#006BAA', 'backrest': '#7C268A', 'seats': '#8A5200',
              'struts': '#535353', 'front': '#00513D', 'rear': '#C03035'}
    overlay = base.copy()
    for name, faces in groups.items():
        mask = Image.new('L', base.size)
        pen = ImageDraw.Draw(mask)
        for _, face in faces:
            pen.polygon([project(p, factor, shift) for p in face], fill=255)
        edge = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(3)),
                                   mask.filter(ImageFilter.MinFilter(3)))
        layer = Image.new('RGBA', base.size, colors[name])
        layer.putalpha(mask.point(lambda v: round(v*.12)))
        overlay = Image.alpha_composite(overlay, layer)
        layer.putalpha(edge)
        overlay = Image.alpha_composite(overlay, layer)
    # FR : Une séparation des boîtes prouve un espace minimal, pas un appui humain.
    # EN: Separated bounds prove a minimum gap, not human support.
    extents = {name: bounds(faces) for name, faces in groups.items()}
    back = extents['backrest'][0][0]
    gaps = {name: back - bounds(people[name])[0][1]
            for name in ('rear-body-fine', 'rear-head-fine')}
    report = dict(
        mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
        crew_sha256=hashlib.sha256(crew.read_bytes()).hexdigest(),
        scan_sha256=hashlib.sha256(scan.read_bytes()).hexdigest(),
        anchors_scan_xy=anchors, anchors_model_x_minus_z=centres,
        scale_px_per_m=abs(factor), picking_uncertainty_px=4,
        picking_uncertainty_m=4/abs(factor), bounds_xyz_m=extents,
        rear_to_backrest_minimum_x_gap_m=gaps,
        manual_load_station_in={'front': 43.80, 'rear': 74.70, 'root_le': 66.34},
        manual_load_offsets_from_root_m={'front': (43.80-66.34)*.0254,
                                         'rear': (74.70-66.34)*.0254},
        limitations=['Static fine crew mesh; no mass distribution inferred.',
                     'A12 wheel anchors are graphic estimates, not surveyed heights.',
                     'Positive x gaps prove separation only from the backrest.',
                     'Seat, belt, wing and cabin contacts are not certified here.',
                     'CG stations are load arms, not backrest or head locations.'])
    for lang in ('fr', 'en'):
        fr = lang == 'fr'
        sheet = Image.new('RGB', (1280, 1030), 'white')
        pen = ImageDraw.Draw(sheet)
        pen.text((25, 15), 'Dossier et occupants : A12' if fr else 'Backrest and occupants: A12',
                 font=font(28), fill='black')
        crop = (90, 820, 510, 1080)
        sheet.paste(overlay.convert('RGB').crop(crop).resize((1008, 624)), (25, 60))
        labels = ('Bleu : vitrage ; violet : dossier ; brun : sièges ; gris : haubans.',
                  'Vert : pilote avant ; rouge : passager arrière.',
                  'Repères inchangés : centres des roues. Dessin A12, PDF 20.',
                  'Projection du maillage, pas une capture FlightGear.',
                  f"Écart minimal au dossier : corps {gaps['rear-body-fine']*1000:.0f} mm ; "
                  f"tête {gaps['rear-head-fine']*1000:.0f} mm.",
                  'Ces écarts du modèle ne sont pas des cotes constructeur.') if fr else (
                  'Blue: glass; purple: backrest; brown: seats; grey: struts.',
                  'Green: front pilot; red: rear occupant.',
                  'Unchanged anchors: wheel centres. Drawing A12, PDF 20.',
                  'Mesh projection, not a FlightGear capture.',
                  f"Minimum backrest gap: body {gaps['rear-body-fine']*1000:.0f} mm; "
                  f"head {gaps['rear-head-fine']*1000:.0f} mm.",
                  'These model gaps are not manufacturer dimensions.')
        for i, label in enumerate(labels):
            pen.text((25, 715+i*40), label, font=font(24), fill='black')
        sheet.save(output/f'a12-cabin-{lang}.png')
        # FR : Dessus isolé, sans aile opaque, pour voir les deux places.
        # EN: Isolated top view, without opaque wings, to show both seats.
        top = Image.new('RGB', (1280, 650), 'white')
        draw = ImageDraw.Draw(top)
        draw.text((25, 15), 'Dessus : intérieur isolé' if fr else 'Top: isolated cabin',
                  font=font(28), fill='black')
        for name in ('glass', 'backrest', 'seats', 'front', 'rear'):
            mask = Image.new('L', top.size)
            pen = ImageDraw.Draw(mask)
            for _, face in groups[name]:
                points = [(80+(p[0]-.8)*600, 330+p[1]*600) for p in face]
                pen.polygon(points, fill=255)
            edge = ImageChops.subtract(mask.filter(ImageFilter.MaxFilter(3)),
                                       mask.filter(ImageFilter.MinFilter(3)))
            layer = Image.new('RGB', top.size, colors[name])
            top.paste(layer, mask=mask.point(lambda v: round(v*.12)))
            top.paste(layer, mask=edge)
        draw = ImageDraw.Draw(top)
        draw.text((25, 590), 'Nez à gauche ; couleurs identiques au profil.' if fr
                  else 'Nose left; same colours as the side view.', font=font(24), fill='black')
        top.save(output/f'cabin-top-{lang}.png')
    (output/'survey.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--aircraft', type=Path, required=True)
    parser.add_argument('--scan', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(survey(args.aircraft, args.scan, args.output), indent=2))
