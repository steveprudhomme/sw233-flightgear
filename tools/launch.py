"""FR : Vérifier un paquet déplaçable et ouvrir une séance FlightGear interactive.
EN: Verify a relocatable package and open an interactive FlightGear session.
"""
import argparse
import hashlib
import json
import re
import shlex
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def required(root, relative):
    """FR : Résoudre le chemin réel et exiger un fichier à l’intérieur du dossier.
    EN: Resolve the real path and require a file within the folder.
    """
    target = (root / relative).resolve()
    if not target.is_relative_to(root.resolve()) or not target.is_file():
        raise ValueError("Fichier absent ou chemin invalide / "
                         f"Missing file or invalid path: {relative}")
    return target


def validate_model_resources(root, model):
    """FR : Parcourir une seule fois les modèles, textures et effets de l’appareil.
    EN: Traverse aircraft-local models, textures and effects once each.
    """
    air = (root / 'Aircraft/SW233').resolve()
    visited = set()

    # FR : Une ressource peut être relative à son fichier ou au dossier Aircraft.
    # EN: A resource can be relative to its owner or to the Aircraft folder.
    def local(owner, reference):
        reference = reference.strip().replace('\\', '/')
        target = ((root / reference) if reference.startswith('Aircraft/')
                  else (owner.parent / reference)).resolve()
        if not target.is_relative_to(air) or not target.is_file():
            raise ValueError('Fichier absent ou chemin invalide / '
                             f'Missing file or invalid path: {reference}')
        return target

    # FR : Éviter les boucles d’inclusion sans ignorer une ressource manquante.
    # EN: Avoid inclusion cycles without skipping missing-resource checks.
    def visit(path):
        path = path.resolve()
        if path in visited:
            return
        visited.add(path)
        if path.suffix.lower() == '.ac':
            for texture in re.findall(r'^\s*texture "([^"\n]+)"',
                                      path.read_text(encoding='utf-8'), re.M):
                local(path, texture)
            return
        if path.suffix.lower() not in {'.xml', '.eff'}:
            return
        tree = ET.parse(path)
        for node in tree.findall('./path') + tree.findall('.//model/path'):
            if node.text and node.text.strip():
                visit(local(path, node.text))
        for node in tree.findall('.//inherits-from'):
            reference = (node.text or '').strip().replace('\\', '/')
            # FR : FlightGear charge ses effets intégrés depuis fgdata au lancement.
            # EN: FlightGear resolves its built-in effects from fgdata at runtime.
            if reference.startswith('Effects/') and '..' not in reference.split('/'):
                continue
            if not reference.endswith('.eff'):
                reference += '.eff'
            visit(local(path, reference))
        for node in tree.findall('.//texture/image') + tree.findall('.//texture/images/*'):
            if node.text and node.text.strip():
                local(path, node.text)

    model = model.resolve()
    if not model.is_relative_to(air) or not model.is_file():
        raise ValueError('Fichier absent ou chemin invalide / '
                         f'Missing file or invalid path: {model}')
    visit(model)


def validate_resources(root):
    """FR : Vérifier les entrées utilisées par les modèles, listes, scripts et aperçus.
    EN: Check the entries used by models, checklists, scripts and previews.
    """
    air = root / 'Aircraft/SW233'
    config = ET.parse(required(air, 'sw233-set.xml'))
    required(air, config.findtext('sim/aero') + '.xml')
    model = required(root, config.findtext('sim/model/path'))
    validate_model_resources(root, model)
    required(air, config.find('sim/checklists').attrib['include'])
    for node in config.findall('sim/sw233/translations/*'):
        required(air, node.attrib['include'])
    for node in config.findall('nasal/*/file'):
        required(air, node.text)
    required(air, 'gui/dialogs/occupants.xml')
    required(air, 'gui/dialogs/checklists.xml')
    required(air, 'gui/dialogs/canopy.xml')
    for preview in config.findall('sim/previews/preview/path'):
        required(air, preview.text)
    if config.find('sim/previews') is not None:
        required(air, 'thumbnail.jpg')
    return air


def verify(root):
    """FR : Comparer les fichiers au manifeste ; ce contrôle n’authentifie pas l’auteur.
    EN: Compare files with the manifest; this check does not authenticate the author.
    """
    manifest = json.loads(required(root, 'manifest.json').read_text(encoding='utf-8'))
    if manifest.get('format') != 1 or not manifest.get('files'):
        raise ValueError('Manifeste absent ou incompatible / Missing or incompatible manifest. '
                         'Reconstruire le paquet / Rebuild the package.')
    for relative, expected in manifest['files'].items():
        actual = hashlib.sha256(required(root, relative).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f'Fichier modifié / Modified file: {relative}. '
                             'Reconstruire un paquet neuf / Build a fresh package.')
    air = validate_resources(root)
    # FR : Refuser aussi les ajouts non répertoriés dans le dossier de l’appareil.
    # EN: Also reject unlisted additions within the aircraft directory.
    for path in air.rglob('*'):
        if path.is_file() and path.relative_to(root).as_posix() not in manifest['files']:
            raise ValueError(f'Fichier non répertorié / Unlisted file: {path.name}')
    return manifest


def command(root, fgfs, fgroot, scenery, mode='ground', http_port=None):
    """FR : Construire des arguments séparés après validation, sans lancer de processus.
    EN: Build separate arguments after validation, without starting a process.
    """
    # FR : L’API peut être appelée sans argparse ; valider avant toute lecture du paquet.
    # EN: The API can be called without argparse; validate before reading the package.
    if mode not in ('ground', 'air'):
        raise ValueError('Mode attendu : ground ou air / Expected mode: ground or air')
    if http_port is not None and (
        isinstance(http_port, bool) or not isinstance(http_port, int)
        or not 1024 <= http_port <= 65535
    ):
        raise ValueError('Port entier de 1024 à 65535 / Integer port from 1024 to 65535')
    verify(root)
    if not fgfs.is_file():
        raise ValueError(f'Programme FlightGear introuvable / FlightGear program not found: {fgfs}')
    required(fgroot, 'defaults.xml')
    required(fgroot, 'version')
    required(scenery, 'Airports/C/Y/J/CYJN.threshold.xml')
    # FR : Une tuile présente ne garantit pas une couverture visuelle complète.
    # EN: A present terrain tile does not guarantee complete visual coverage.
    terrain = scenery / 'Terrain/w080n40/w074n45'
    if not terrain.is_dir() or not any(terrain.glob('*.btg*')):
        raise ValueError('Terrain CYJN absent / CYJN terrain missing. '
                         'Installer la zone dans scenery / Install the area in scenery.')
    # FR : Ne pas joindre ces arguments pour les exécuter dans un interpréteur de commandes.
    # EN: Do not join these arguments for execution through a command shell.
    args = [str(fgfs.resolve()), f'--fg-root={fgroot.resolve()}',
            f'--fg-aircraft={(root / "Aircraft").resolve()}',
            f'--fg-scenery={scenery.resolve()}', '--aircraft=sw233', '--airport=CYJN',
            '--heading=010', '--start-date-gmt=2026:06:21:16:45:00', '--wind=0@0',
            '--disable-real-weather-fetch', '--disable-terrasync', '--geometry=1280x720']
    args += ['--on-ground', '--vc=0'] if mode == 'ground' else [
        '--in-air', '--altitude=5000', '--vc=60']
    if http_port is not None:
        args.append(f'--httpd={http_port}')
    return args


def main():
    """FR : Afficher le contrôle ou ouvrir la séance demandée par l’utilisateur.
    EN: Display verification or open the session requested by the user.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--package', type=Path, default=Path(__file__).resolve().parent,
                        help='Dossier du paquet / Package folder')
    parser.add_argument('--fgfs', type=Path, required=True,
                        help='Programme FlightGear / FlightGear executable')
    parser.add_argument('--fg-root', type=Path, required=True,
                        help='Données FlightGear / FlightGear data folder')
    parser.add_argument('--scenery', type=Path, required=True,
                        help='Dossier du décor / Scenery folder')
    parser.add_argument('--mode', choices=['ground', 'air'], default='ground',
                        help='Départ au sol ou en vol / Start on the ground or in flight')
    parser.add_argument('--check', action='store_true',
                        help='Vérifier sans lancer / Check without starting FlightGear')
    parser.add_argument('--http-port', type=int,
                        help='Port de test facultatif / Optional test port')
    args = parser.parse_args()
    try:
        root = args.package.resolve()
        argv = command(root, args.fgfs, args.fg_root, args.scenery, args.mode, args.http_port)
        revision = verify(root).get('source_revision', 'inconnue / unknown')
        print(f'Paquet vérifié / Package verified: {root}\n'
              f'Révision source / Source revision: {revision}')
        print('Scène CYJN détectée / CYJN scenery detected. '
              'Vérifier la couverture dans FlightGear / Check coverage in FlightGear.')
        print(subprocess.list2cmdline(argv) if sys.platform == 'win32' else shlex.join(argv))
        if not args.check:
            options = {}
            if sys.platform == 'win32':
                startup = subprocess.STARTUPINFO()
                startup.dwFlags |= subprocess.STARTF_USESHOWWINDOW
                # FR : Ce lanceur est interactif ; les bancs automatisés ont leur propre lanceur.
                # EN: This launcher is interactive; automated benches use their own launcher.
                startup.wShowWindow = 1
                options['startupinfo'] = startup
            process = subprocess.Popen(argv, cwd=root, **options)
            print(f'FlightGear lancé / FlightGear started, PID {process.pid}. Mode: {args.mode}.')
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError, ET.ParseError) as exc:
        print(f'Erreur / Error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
