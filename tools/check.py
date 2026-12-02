"""FR : Vérifier les sources, le XML, les chemins et les mentions DCO.
EN: Check sources, XML, paths and DCO trailers.
"""

import argparse
import re
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".xml", ".eff", ".ac", ".md", ".py", ".yml", ".toml", ".txt"}


def git(*args):
    """FR : Lire Git en UTF-8 sans dépendre de la langue du système.
    EN: Read Git as UTF-8 independently of the system locale.
    """
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True, encoding="utf-8")


def check_sources():
    """FR : Examiner les fichiers suivis et les six axes du modèle de vol.
    EN: Inspect tracked files and the six flight-model axes.
    """
    errors = []
    # FR : NUL sépare les vrais noms ; Git ne transforme plus les accents en échappements.
    # EN: NUL separates actual names; Git no longer escapes accented characters.
    # FR : Un retour à la ligne dans un nom ne crée pas une fausse entrée.
    # EN: A newline inside a name does not create a false entry.
    for relative in filter(None, git("ls-files", "-z").split("\0")):
        path = ROOT / relative
        # FR : Vérifier les sources suivies, pas les fichiers de construction non suivis.
        # EN: Check tracked sources, not untracked build output.
        if relative.startswith(("build/", "dist/", "work/", ".venv/")):
            errors.append(f"Generated/private content tracked: {relative}")
        if path.suffix in TEXT_SUFFIXES or path.name.startswith("."):
            text = path.read_text(encoding="utf-8")
            if not text.endswith("\n"):
                errors.append(f"Missing final newline: {relative}")
            if any(line.rstrip() != line for line in text.splitlines()):
                errors.append(f"Trailing whitespace: {relative}")
        # FR : Une lecture XML réussie ne valide pas les coefficients aérodynamiques.
        # EN: Successful XML parsing does not validate aerodynamic coefficients.
        if path.suffix in {".xml", ".eff"}:
            ET.parse(path)
            if "TODO_" in path.read_text(encoding="utf-8"):
                errors.append(f"Unresolved numeric placeholder: {relative}")
    source = ROOT / "src" / "SW233"
    config = ET.parse(source / "sw233-set.xml").getroot()
    model = config.findtext("sim/model/path")
    if not model or not model.startswith("Aircraft/"):
        errors.append("Model path must be relative to Aircraft/")
    elif not (ROOT / "src" / model.removeprefix("Aircraft/")).is_file():
        errors.append(f"Missing model: {model}")
    fdm = ET.parse(source / "sw233.xml").getroot()
    # FR : La présence des axes est un contrôle de structure, pas un essai de vol.
    # EN: Axis presence is a structural check, not a flight test.
    axes = {axis.attrib["name"] for axis in fdm.findall("aerodynamics/axis")}
    if axes != {"LIFT", "DRAG", "SIDE", "ROLL", "PITCH", "YAW"}:
        errors.append("Missing aerodynamic axis")
    if errors:
        raise ValueError("\n".join(errors))


def check_dco(revision):
    """FR : Vérifier la mention de contribution dans chaque commit sélectionné.
    EN: Check the contribution sign-off in every selected commit.
    """
    # FR : Git interprète la révision ou l’intervalle ; une sélection vide est une erreur.
    # EN: Git interprets the revision or range; an empty selection is an error.
    commits = git("rev-list", revision).splitlines()
    if not commits:
        raise ValueError("No commits selected for DCO validation")
    for commit in commits:
        message = git("show", "-s", "--format=%B", commit)
        # FR : Lire les mentions finales, sans accepter une phrase au milieu du message.
        # EN: Parse final trailers instead of accepting a sentence in the message body.
        trailers = subprocess.check_output(
            ["git", "interpret-trailers", "--parse"],
            input=message, text=True, encoding="utf-8", cwd=ROOT,
        )
        if not re.search(r"^Signed-off-by: .+ <[^<>\s]+@[^<>\s]+>$", trailers, re.M):
            raise ValueError(f"Missing DCO trailer: {commit}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dco", help="Git revision or range; for example origin/main..HEAD")
    args = parser.parse_args()
    check_sources()
    if args.dco:
        check_dco(args.dco)
    print("Sources vérifiées / Source checks passed"
          + ("; mentions DCO présentes / DCO trailers present" if args.dco else ""))
