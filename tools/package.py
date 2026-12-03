"""FR : Construire un paquet FlightGear sans écraser une installation.
EN: Build a FlightGear package without overwriting an installation.
"""

import argparse
import hashlib
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageOps

if __package__:
    from .crew import finish_crew
    from .launch import validate_resources
    from .livery import finish_livery
    from .panel import finish_panel
    from .versioning import project_version
else:
    from crew import finish_crew
    from launch import validate_resources
    from livery import finish_livery
    from panel import finish_panel
    from versioning import project_version

ROOT = Path(__file__).resolve().parents[1]


def package(output: Path, preview: Path | None = None) -> Path:
    """FR : Copier les sources, créer les textures et consigner les empreintes.
    EN: Copy sources, create textures and record fingerprints.

    FR : output reçoit Aircraft et les aides ; preview est une capture JPEG facultative.
    EN: output receives Aircraft and help files; preview is an optional JPEG capture.
    FR : Ne jamais supprimer un dossier existant après un échec ; conserver le diagnostic.
    EN: Never delete an existing folder after failure; preserve it for diagnosis.
    """
    version = project_version()
    destination = output / "Aircraft" / "SW233"
    extras = [output / name for name in
              ("launch.py", "start-sw233.cmd", "LICENSE.md", "LIRE-MOI.txt",
               "VERSION", "README.en.txt", "manifest.json")]
    # FR : Refuser tout fichier de sortie existant avant la première copie.
    # EN: Reject existing output files before the first copy.
    if destination.exists() or any(path.exists() for path in extras):
        raise FileExistsError(f"Destination already exists: {destination}")
    # FR : Vérifier l’aperçu avant de créer un paquet partiel.
    # EN: Validate the preview before creating a partial package.
    if preview is not None:
        with Image.open(preview) as image:
            if image.format != 'JPEG' or image.width < 1024 or image.height < 600:
                raise ValueError('Apercu attendu : capture JPEG native, au moins 1024 x 600.')
            image.verify()
    shutil.copytree(ROOT / "src" / "SW233", destination)
    # FR : Ces finitions génèrent les ressources originales à partir des recettes.
    # EN: These finishers generate original resources from the recipes.
    finish_panel(destination / "Models")
    finish_livery(destination / "Models")
    finish_crew(destination / "Models")
    if preview is not None:
        previews = destination / 'Previews'
        previews.mkdir()
        shutil.copyfile(preview, previews / 'sw233-exterior.jpg')
        with Image.open(preview) as image:
            # FR : Ajouter des marges noires, sans déformer ni recadrer le planeur.
            # EN: Add black padding without stretching or cropping the glider.
            thumbnail = ImageOps.pad(image.convert('RGB'), (171, 128),
                                     method=Image.Resampling.LANCZOS, color='black')
            thumbnail.save(destination / 'thumbnail.jpg', quality=95)
        config_path = destination / 'sw233-set.xml'
        config = ET.parse(config_path)
        node = ET.SubElement(ET.SubElement(config.find('sim'), 'previews'), 'preview')
        ET.SubElement(node, 'type').text = 'exterior'
        ET.SubElement(node, 'path').text = 'Previews/sw233-exterior.jpg'
        ET.SubElement(node, 'splash', type='bool').text = 'true'
        ET.indent(config, space='    ')
        config.write(config_path, encoding='utf-8', xml_declaration=True)
    # FR : Refuser une dépendance manquante avant de déclarer le paquet complet.
    # EN: Reject missing dependencies before declaring the package complete.
    validate_resources(output)
    shutil.copyfile(ROOT / "tools/launch.py", output / "launch.py")
    shutil.copyfile(ROOT / "LICENSE.md", output / "LICENSE.md")
    (output / "VERSION").write_text(version + "\n", encoding="utf-8")
    (output / "start-sw233.cmd").write_text(
        '@echo off\npython "%~dp0launch.py" %*\nexit /b %errorlevel%\n', encoding='ascii')
    # FR : Les deux notices restent voisines et emploient la même commande.
    # EN: Keep both notices together and use the same command in each language.
    command = ('python launch.py --fgfs "FGFS_PATH" --fg-root "FGDATA_PATH" '
               '--scenery "TERRASYNC_PATH" --check')
    (output / "LIRE-MOI.txt").write_text(
        "SW233 - GPL-3.0-only. Français. English: README.en.txt.\n"
        "But : vérifier le paquet, puis démarrer au sol.\n"
        "Prévoir Python 3.11+, FlightGear et son décor, installés séparément.\n"
        "1. Ouvrir un terminal dans ce dossier.\n"
        "2. Remplacer les trois chemins ci-dessous ; garder les guillemets.\n"
        "FGFS_PATH : programme FlightGear ; FGDATA_PATH : données de FlightGear.\n"
        "TERRASYNC_PATH : dossier du décor.\n"
        + command + "\n"
        "3. Vérifier que le contrôle réussit. Sinon, lire le fichier ou chemin signalé.\n"
        "4. Retirer --check pour démarrer au sol à CYJN.\n"
        "Option --mode air : départ à 5000 ft / 60 kt, sans pilote automatique.\n"
        "Fermer la fenêtre FlightGear à la fin.\n"
        "Le manifeste détecte les modifications ; il ne prouve pas l’authenticité.\n"
        "FlightGear et les scènes ne sont pas inclus. Vérifier la couverture du terrain.\n"
        "Guide : https://github.com/steveprudhomme/sw233-flightgear/blob/"
        "fix/lot46-canopy-silhouette/INSTALL.md\n", encoding="utf-8")
    (output / "README.en.txt").write_text(
        "SW233 - GPL-3.0-only. English. Français: LIRE-MOI.txt.\n"
        "Goal: check the package, then start on the ground.\n"
        "You need Python 3.11+, FlightGear and scenery, installed separately.\n"
        "1. Open a terminal in this folder.\n"
        "2. Replace the three paths below; keep the quotation marks.\n"
        "FGFS_PATH: FlightGear program; FGDATA_PATH: FlightGear data.\n"
        "TERRASYNC_PATH: scenery folder.\n"
        + command + "\n"
        "3. Check that validation succeeds. Otherwise, read the reported file or path.\n"
        "4. Remove --check to start on the ground at CYJN.\n"
        "Optional --mode air: start at 5000 ft / 60 kt, without an autopilot.\n"
        "Close the FlightGear window when finished.\n"
        "The manifest detects changes; it does not prove authenticity.\n"
        "FlightGear and scenery are not included. Check terrain coverage.\n"
        "Guide: https://github.com/steveprudhomme/sw233-flightgear/blob/"
        "fix/lot46-canopy-silhouette/INSTALL.en.md\n", encoding="utf-8")
    # FR : Une archive sans dossier Git reste constructible, avec révision inconnue.
    # EN: An archive without Git metadata can still build, with an unknown revision.
    try:
        revision = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT,
                                           text=True, stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        revision = 'unknown'
    # FR : Exclure le manifeste de sa propre empreinte ; inclure les deux notices.
    # EN: Exclude the manifest from its own hash; include both notices.
    files = sorted([p for p in destination.rglob('*') if p.is_file()] + extras[:-1])
    manifest = dict(format=1, project_version=version, source_revision=revision, files={
        p.relative_to(output).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in files})
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2), encoding='utf-8')
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "build")
    parser.add_argument("--preview", type=Path, help="Capture JPEG native / Native JPEG capture")
    args = parser.parse_args()
    print(package(args.output, args.preview).resolve())
