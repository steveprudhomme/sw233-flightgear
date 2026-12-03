"""FR : Vérifier le premier manuel DITA bilingue avec les DTD OASIS officielles.
EN: Check the initial bilingual DITA manual against official OASIS DTDs.
"""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANUAL = ROOT / "docs/dita"
XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"
KINDS = {"concept": "Concept", "task": "Task", "reference": "Reference", "map": "Map"}


def grammar_digest(grammar_root):
    """FR : Identifier les octets de toutes les DTD et de leurs modules locaux.
    EN: Identify the bytes of every DTD and its local modules.
    """
    folder = grammar_root / "dtd"
    digest = hashlib.sha256()
    files = sorted((path for path in folder.rglob("*") if path.is_file()),
                   key=lambda path: path.relative_to(folder).as_posix())
    if not files:
        raise ValueError("DTD absentes / Missing DTDs")
    for path in files:
        digest.update(path.relative_to(folder).as_posix().encode())
        digest.update(b"\0")
        digest.update(path.read_bytes())
        digest.update(b"\0")
    return digest.hexdigest(), len(files)


def read_topic(path, language):
    """FR : Contrôler le profil local sans charger les entités externes.
    EN: Check the local profile without loading external entities.
    """
    text = path.read_text(encoding="utf-8")
    # FR : Les sujets du projet n'ont pas de sous-ensemble DTD interne.
    # EN: Project topics have no internal DTD subset.
    if re.search(r"<!DOCTYPE[^>]*\[", text, re.S):
        raise ValueError(f"Sous-ensemble interne interdit / Internal subset forbidden: {path}")
    tree = ET.fromstring(text)
    if tree.tag not in KINDS or tree.get(XML_LANG) != language:
        raise ValueError(f"Type ou langue invalide / Invalid type or language: {path}")
    declaration = (f'<!DOCTYPE {tree.tag} PUBLIC "-//OASIS//DTD DITA '
                   f'{KINDS[tree.tag]}//EN" "{tree.tag}.dtd">')
    if declaration not in text:
        raise ValueError(f"Déclaration DITA inattendue / Unexpected DITA declaration: {path}")
    for element in tree.iter():
        target = element.get("href")
        if not target:
            continue
        parts = urlsplit(target)
        if parts.scheme or parts.netloc:
            continue
        linked = (path.parent / unquote(parts.path)).resolve() if parts.path else path
        if not linked.is_relative_to(ROOT) or not linked.is_file():
            raise ValueError(f"Lien local invalide / Invalid local link: {path}: {target}")
        if parts.fragment and linked.suffix in {".dita", ".ditamap"}:
            ids = {node.get("id") for node in ET.parse(linked).iter()}
            if any(part not in ids for part in parts.fragment.split("/")):
                raise ValueError(f"Repère DITA absent / Missing DITA ID: {target}")
    return tree


def check(grammar_root, manual=MANUAL):
    """FR : Vérifier la grammaire, les paires, les liens et les DTD réelles.
    EN: Check grammar identity, pairs, links and actual DTD validity.
    """
    grammar_root = grammar_root.resolve()
    provenance = json.loads((manual / "grammars.json").read_text(encoding="utf-8"))
    digest, count = grammar_digest(grammar_root)
    if (digest != provenance["dtd_tree_sha256"]
            or count != provenance["dtd_file_count"]):
        raise ValueError("Grammaire différente / Grammar differs from the official recorded copy")
    inventory = json.loads((manual / "topics.json").read_text(encoding="utf-8"))
    for relative, expected in inventory["markdown_sources"].items():
        source = (ROOT / relative).resolve()
        if not source.is_relative_to(ROOT) or not source.is_file():
            raise ValueError(f"Source absente / Missing source: {relative}")
        normalized = source.read_text(encoding="utf-8").replace("\r\n", "\n")
        if hashlib.sha256(normalized.encode()).hexdigest() != expected:
            raise ValueError(f"Relecture DITA requise / DITA review required: {relative}")
    pairs = inventory["pairs"]
    files = []
    for pair in pairs:
        paths = [(manual / pair[lang]).resolve() for lang in ("fr", "en")]
        if any(not path.is_relative_to(manual.resolve()) for path in paths):
            raise ValueError("Sujet hors du manuel / Topic outside the manual")
        french, english = [read_topic(path, language) for path, language in
                           zip(paths, ("fr-CA", "en-CA"))]
        # FR : Les textes sont traduits ; les identifiants et commandes restent identiques.
        # EN: Prose is translated; identifiers and commands remain identical.
        for selector in (".//codeblock", ".//filepath"):
            if ([node.text for node in french.findall(selector)]
                    != [node.text for node in english.findall(selector)]):
                raise ValueError(f"Commande différente / Command differs: {pair}")
        if (french.tag != english.tag or french.get("id") != english.get("id")
                or len(french.findall(".//step")) != len(english.findall(".//step"))):
            raise ValueError(f"Paire divergente / Divergent pair: {pair}")
        files.extend(paths)
    actual = set(manual.rglob("*.dita")) | set(manual.rglob("*.ditamap"))
    if len(set(files)) != len(files) or set(files) != actual:
        raise ValueError("Inventaire DITA incomplet / Incomplete DITA inventory")
    shell = shutil.which("pwsh") or shutil.which("powershell")
    if not shell:
        raise ValueError("PowerShell requis pour les DTD / PowerShell required for DTD validation")
    # FR : Le sous-processus lit uniquement les fichiers de la liste contrôlée.
    # EN: The subprocess reads only the files in the checked list.
    with tempfile.TemporaryDirectory(prefix="sw233-dita-") as temp:
        listing = Path(temp) / "files.json"
        listing.write_text(json.dumps([str(path) for path in files]), encoding="utf-8")
        result = subprocess.run(
            [shell, "-NoProfile", "-File", str(ROOT / "tools/validate_dita.ps1"),
             "-Grammars", str(grammar_root), "-FileList", str(listing)],
            check=True, capture_output=True, text=True, encoding="utf-8-sig",
        )
    validation = json.loads(result.stdout)
    if validation["dtd_validated"] != len(files):
        raise ValueError("Validation partielle / Partial validation")
    return {
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "edition": provenance["edition"], "dtd_tree_sha256": digest,
        "pairs": len(pairs), "validation": validation,
        "files": {path.relative_to(ROOT).as_posix():
                  hashlib.sha256(path.read_bytes()).hexdigest() for path in files},
        "limits": ["No complete manual conversion", "Publication checks recorded separately",
                   "No reader trial", "No complete WCAG, STE or ISO audit"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grammars", required=True, type=Path,
                        help="Dossier extrait OASIS / Extracted OASIS folder")
    parser.add_argument("--report", type=Path,
                        help="Rapport JSON facultatif / Optional JSON report")
    args = parser.parse_args()
    try:
        report = check(args.grammars)
    except (ValueError, OSError, ET.ParseError, subprocess.CalledProcessError) as error:
        detail = (error.stderr.strip() if isinstance(error, subprocess.CalledProcessError)
                  else str(error))
        sys.exit("Validation DITA impossible / DITA validation failed: " + detail +
                 "\nVérifier la grammaire et le sujet indiqué / Check the grammar and named topic.")
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"DITA : {report['validation']['dtd_validated']} fichiers / files; "
          f"{report['pairs']} paires / pairs")
