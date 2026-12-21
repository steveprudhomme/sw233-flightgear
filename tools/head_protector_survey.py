"""FR : Relever le panneau gris exporté, sans déduire de cotes constructeur.
EN: Survey the exported grey panel without inferring manufacturer dimensions.
"""
import argparse
import hashlib
import json
from pathlib import Path

from tools.parts_atlas import bounds, draw_part, read_mesh


def survey(mesh, output):
    """FR : Conserver les sommets de la coupe centrale et les limites des pièces.
    EN: Retain central-section vertices and part bounds.
    """
    palette, objects = read_mesh(mesh)
    output.mkdir(parents=True, exist_ok=True)
    names = ('dossier-arriere-moule', 'passage-sangle-demi-lune',
             'sangle-dossier-arriere', 'vis-dossier-arriere')
    faces = [face for name in names for face in objects[name]]
    for language in ('fr', 'en'):
        title = ('Panneau gris et passage de sangle' if language == 'fr'
                 else 'Grey panel and strap opening')
        draw_part(output/f'head-protector-{language}.png', title, faces, palette, language)
    points = {tuple(p) for _, face in objects[names[0]] for p in face}
    section = sorted((p for p in points if abs(p[1]) < 1e-6), key=lambda p: p[2])
    report = dict(
        mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
        parts={name: bounds(objects[name]) for name in names},
        centre_section_xyz_m=section,
        limitations=['Exported model dimensions only; no manufacturer dimensions inferred.',
                     'Central section uses exported vertices; the strap opening interrupts it.',
                     'Native framing checked separately; '
                     'dark lighting does not validate moulding.'])
    (output/'survey.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mesh', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    survey(args.mesh, args.output)
