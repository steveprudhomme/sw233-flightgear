"""FR : Contrôler les traductions suivies, leurs commandes et leurs liens locaux.
EN: Check tracked translations, their commands and their local links.
"""

import hashlib
import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = "docs/i18n/traductions.json"
FENCES = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.M | re.S)
LINKS = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def fingerprint(text):
    """FR : Ignorer la différence de fins de ligne Windows/Linux, pas le contenu.
    EN: Ignore Windows/Linux line-ending differences, not content changes.
    """
    return hashlib.sha256(text.replace("\r\n", "\n").encode("utf-8")).hexdigest()


def local_file(root, name):
    """FR : Refuser une cible absente ou située hors du dépôt.
    EN: Reject a missing target or a path outside the repository.
    """
    candidate = (root / name).resolve()
    if not candidate.is_relative_to(root.resolve()) or not candidate.is_file():
        raise ValueError(f"Missing or external local file: {name}")
    return candidate


def check_links(root, page, text):
    """FR : Contrôler les fichiers liés ; les ancres et sites externes restent à relire.
    EN: Check linked files; anchors and external sites still need review.
    """
    # FR : Une commande peut contenir une syntaxe ressemblant à un lien Markdown.
    # EN: A command may contain syntax that resembles a Markdown link.
    prose = FENCES.sub("", text)
    for target in LINKS.findall(prose):
        parsed = urlsplit(target.strip().strip("<>"))
        if parsed.scheme or parsed.netloc or not parsed.path:
            continue
        local_file(root, page.parent / unquote(parsed.path))


def check(root=ROOT):
    """FR : Refuser une source modifiée sans relecture et une commande traduite.
    EN: Reject source changes without review and translated command blocks.
    """
    root = root.resolve()
    manifest = json.loads(local_file(root, MANIFEST).read_text(encoding="utf-8"))
    if manifest.get("format") != 1 or not manifest.get("translations"):
        raise ValueError("Unsupported or empty translation manifest")
    seen = set()
    for entry in manifest["translations"]:
        source = local_file(root, entry["source"])
        translation = local_file(root, entry["translation"])
        # FR : Une seule paire par fichier empêche deux états de suivi contradictoires.
        # EN: One pair per file prevents contradictory tracking states.
        if source == translation or source in seen or translation in seen:
            raise ValueError("Duplicate translation pair")
        seen.update((source, translation))
        original = source.read_text(encoding="utf-8")
        translated = translation.read_text(encoding="utf-8")
        if fingerprint(original) != entry["source_sha256"]:
            raise ValueError(f"Translation needs review: {entry['translation']}")
        # FR : Les blocs copiables restent identiques, y compris leur ordre et leur langue.
        # EN: Copyable blocks remain identical, including order and language tags.
        if FENCES.findall(original) != FENCES.findall(translated):
            raise ValueError(f"Command blocks differ: {entry['translation']}")
        check_links(root, source, original)
        check_links(root, translation, translated)
    return len(manifest["translations"])


if __name__ == "__main__":
    print(f"Translations checked / Traductions vérifiées : {check()}")
