"""FR : Comparer le maillage fermé au dessin A12, sans déformation.
EN: Compare the closed mesh with drawing A12 without distortion.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

from tools.parts_atlas import bounds, font, read_mesh

ROOT = Path(__file__).resolve().parents[1]


def similarity(source, target):
    """FR : Calculer échelle uniforme, rotation et translation sur deux repères.
    EN: Compute uniform scale, rotation and translation from two anchors.
    """
    a, b = source
    c, d = target
    u = complex(b[0] - a[0], b[1] - a[1])
    v = complex(d[0] - c[0], d[1] - c[1])
    if abs(u) < 1e-9 or abs(v) < 1e-9:
        raise ValueError("Distinct anchors required")
    factor = v / u
    shift = complex(*c) - factor * complex(*a)
    return factor, shift


def project(point, factor, shift):
    value = factor * complex(point[0], -point[2]) + shift
    return value.real, value.imag


def build(scan, mesh, output):
    output.mkdir(parents=True, exist_ok=True)
    base = Image.open(scan).convert("RGB")
    if base.size != (1082, 1400):
        raise ValueError("Expected the archived 1082 x 1400 A12 scan")
    _, objects = read_mesh(mesh)
    centres = []
    for name in ("roue", "roulette"):
        extent = bounds(objects[name])
        centres.append(((extent[0][0] + extent[0][1]) / 2, -(extent[2][0] + extent[2][1]) / 2))
    # FR : Centres estimés sur le scan, à distinguer des stations cotées.
    # EN: Centres estimated on the scan, distinct from dimensioned stations.
    target = [(367, 1044), (917, 975)]
    factor, shift = similarity(centres, target)
    groups = {
        "skin": (
            "fuselage",
            "raccord-arriere",
            "patin",
            "poignee-nez",
            "derive",
            "gouvernail-direction",
            "empennage-1",
            "empennage1",
            "profondeur-1",
            "profondeur1",
            "roue",
            "roulette",
        ),
        "glass": ("pare-brise", "verriere", "vitrage-gauche", "vitrage-droit"),
        "wing": ("aile-1", "aile1"),
    }
    overlay = base.convert("RGBA")
    model = Image.new("RGBA", base.size, "white")
    colors = {"skin": (210, 30, 95), "glass": (0, 107, 170), "wing": (119, 76, 15)}
    for group, names in groups.items():
        mask = Image.new("L", base.size)
        pen = ImageDraw.Draw(mask)
        for name in names:
            for _, face in objects[name]:
                pen.polygon([project(p, factor, shift) for p in face], fill=255)
        # FR : Union des faces : aucune couture interne ne cache le plan.
        # EN: Union of faces: internal mesh edges do not obscure the drawing.
        edge = ImageChops.subtract(
            mask.filter(ImageFilter.MaxFilter(3)), mask.filter(ImageFilter.MinFilter(3))
        )
        tint = Image.new("RGBA", base.size, colors[group] + (0,))
        tint.putalpha(mask.point(lambda value: round(value * 0.16)))
        overlay = Image.alpha_composite(overlay, tint)
        line = Image.new("RGBA", base.size, colors[group] + (0,))
        line.putalpha(edge)
        overlay = Image.alpha_composite(overlay, line)
        model = Image.alpha_composite(model, tint)
        model = Image.alpha_composite(model, line)
    for canvas in (overlay, model):
        pen = ImageDraw.Draw(canvas)
        for index, (x, y) in enumerate(target, 1):
            pen.line((x - 7, y, x + 7, y), fill="black", width=2)
            pen.line((x, y - 7, x, y + 7), fill="black", width=2)
            pen.text((x + 9, y + 5), str(index), font=font(15), fill="black")
    crop = (45, 740, 1000, 1155)
    for language in ("fr", "en"):
        fr = language == "fr"
        title = "A12 : manuel et modèle fermé" if fr else "A12: manual and closed model"
        labels = (
            ("Manuel seul", "Maillage seul", "Superposition")
            if fr
            else ("Manual only", "Mesh only", "Overlay")
        )
        sheet = Image.new("RGB", (1015, 1515), "white")
        pen = ImageDraw.Draw(sheet)
        pen.text((30, 15), title, font=font(27), fill="black")
        for i, (canvas, label) in enumerate(zip((base, model, overlay), labels)):
            y = 65 + i * 455
            pen.text((30, y), label, font=font(21), fill="black")
            sheet.paste(canvas.convert("RGB").crop(crop), (30, y + 30))
        note = (
            "Rose : coque/train/queue ; bleu : vitrage ; brun : ailes."
            if fr
            else "Pink: skin/gear/tail; blue: glass; brown: wings."
        )
        pen.text((30, 1430), note, font=font(19), fill="black")
        note = (
            "Projection du maillage, pas une capture FlightGear. Repères 1 et 2 : roues."
            if fr
            else "Mesh projection, not a FlightGear capture. Anchors 1 and 2: wheels."
        )
        pen.text((30, 1460), note, font=font(18), fill="black")
        sheet.save(output / f"a12-profile-{language}.png")
    overlay.convert("RGB").crop((85, 820, 510, 1075)).resize((1275, 765)).save(
        output / "a12-canopy.png"
    )
    report = dict(
        source_pdf_page=20,
        printed_page="A12",
        scan_size=list(base.size),
        scan_sha256=hashlib.sha256(scan.read_bytes()).hexdigest(),
        mesh_sha256=hashlib.sha256(mesh.read_bytes()).hexdigest(),
        anchors_model_x_minus_z=centres,
        anchors_scan_xy=target,
        scale_px_per_m=abs(factor),
        rotation_deg=math.degrees(math.atan2(factor.imag, factor.real)),
        translation_xy=[shift.real, shift.imag],
        picking_uncertainty_px=4,
        picking_uncertainty_m=4 / abs(factor),
        included_groups=groups,
        limitations=[
            "Closed static mesh; no textures, crew or wheel offset animation.",
            "Wheel centres picked visually; scan is a weight-and-balance diagram.",
            "Uniform similarity; no independent horizontal/vertical scaling.",
            "This fit cannot establish absolute manufacturer heights.",
        ],
    )
    (output / "registration.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", type=Path, required=True)
    parser.add_argument("--mesh", type=Path, default=ROOT / "src/SW233/Models/sw233.ac")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(build(args.scan, args.mesh, args.output), indent=2))
