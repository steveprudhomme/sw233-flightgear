"""FR : Mesurer le vide entre le point de traction et la coque du modèle.
EN: Measure the gap between the force point and the model shell.
"""

import argparse
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from tools.parts_atlas import font, read_mesh

ROOT = Path(__file__).resolve().parents[1]


def vertical_hits(faces, x, y):
    """FR : Couper les triangles par une verticale aux coordonnées x, y.
    EN: Intersect triangles with a vertical line at coordinates x, y.
    """
    hits = []
    for _, polygon in faces:
        for index in range(1, len(polygon) - 1):
            a, b, c = np.asarray([polygon[0], polygon[index], polygon[index + 1]])
            matrix = np.column_stack((b[:2] - a[:2], c[:2] - a[:2]))
            if abs(np.linalg.det(matrix)) < 1e-12:
                continue
            u, v = np.linalg.solve(matrix, np.array([x, y]) - a[:2])
            if min(u, v) >= -1e-8 and u + v <= 1 + 1e-8:
                hits.append(float(a[2] + u * (b[2] - a[2]) + v * (c[2] - a[2])))
    if not hits:
        raise ValueError('Intersection absente / No shell intersection')
    return sorted(set(round(z, 9) for z in hits))


def run(output):
    """FR : Ne déduire aucune dimension réelle de cette mesure du modèle.
    EN: Do not infer any real aircraft dimension from this model measurement.
    """
    output.mkdir(parents=True, exist_ok=False)
    mesh = ROOT / 'src/SW233/Models/sw233.ac'
    fdm = ROOT / 'src/SW233/sw233.xml'
    _, objects = read_mesh(mesh)
    forces = ET.parse(fdm).findall('external_reactions/force')
    report = {'mesh_sha256': hashlib.sha256(mesh.read_bytes()).hexdigest(),
              'fdm_sha256': hashlib.sha256(fdm.read_bytes()).hexdigest(),
              'frame': 'metres: x aft, y right, z up; VRP zero', 'forces': [],
              'scope_fr': 'Mesures du modèle uniquement, pas des cotes constructeur.',
              'scope_en': 'Model measurements only, not manufacturer dimensions.'}
    for force in forces:
        point = force.find('location')
        if point.get('unit') != 'IN':
            raise ValueError('Unité inattendue / Unexpected unit')
        xyz = [float(point.findtext(axis)) * .0254 for axis in 'xyz']
        lower = vertical_hits(objects['fuselage'], *xyz[:2])[0]
        report['forces'].append({'name': force.get('name'), 'point_m': xyz,
                                 'shell_lower_z_m': lower,
                                 'vertical_gap_m': lower - xyz[2]})
    (output / 'survey.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n',
                                      encoding='utf-8')
    for language in ('fr', 'en'):
        french = language == 'fr'
        image = Image.new('RGB', (1200, 850), 'white')
        draw = ImageDraw.Draw(image)
        draw.text((30, 20), 'Point du câble et coque / Cable point and shell',
                  fill='#152a40', font=font(28))
        title = ('Mesure du modèle — pas une cote constructeur' if french else
                 'Model measurement — not a manufacturer dimension')
        draw.text((30, 65), title, fill='#152a40', font=font(22))

        def project(p):
            return 130 + p[0] * 700, 380 - p[2] * 700

        for name, colour in (('fuselage', '#cad1d7'), ('poignee-nez', '#425b78')):
            for _, polygon in objects[name]:
                if all(p[0] <= 1.25 for p in polygon):
                    points = [project(p) for p in polygon]
                    draw.line(points + points[:1], fill=colour, width=1)
        point = report['forces'][0]['point_m']
        lower = report['forces'][0]['shell_lower_z_m']
        a, b = project(point), project((point[0], 0, lower))
        draw.line((a, b), fill='#ac253d', width=4)
        draw.ellipse((a[0]-6, a[1]-6, a[0]+6, a[1]+6), fill='#ac253d')
        gap = report['forces'][0]['vertical_gap_m'] * 1000
        label = f'{gap:.1f} mm ' + ('de vide vertical' if french else 'vertical gap')
        draw.text((a[0]+20, (a[1]+b[1])/2), label, fill='#ac253d', font=font(22))
        coordinates = ' ; '.join(f'{axis} = {value:.3f} m'
                                 for axis, value in zip('xyz', point))
        draw.text((30, 800), coordinates,
                  fill='#152a40', font=font(22))
        image.save(output / f'section-{language}.png')
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path)
    run(parser.parse_args().output)
