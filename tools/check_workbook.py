"""FR : Reconstruire le tutoriel dans un nouveau dossier d’exercice.
EN: Rebuild the tutorial in a new practice folder.
"""

import argparse
import ast
import re
import subprocess
import sys
from pathlib import Path, PureWindowsPath

ROOT = Path(__file__).resolve().parents[1]
BLOCK = re.compile(
    r"<!-- atelier-fichier: ([^\n]+?) -->\n```(?:python|xml|nasal)\n(.*?)\n```", re.S
)


def rebuild(destination):
    """FR : Assembler les blocs du projet, exécuter les recettes puis comparer.
    EN: Assemble project blocks, execute recipes, then compare the results.

    FR : Les recettes Python sont du code exécuté volontairement, pas isolé.
    EN: Python recipes are deliberately executed code, not sandboxed code.
    """
    destination = destination.resolve()
    if destination.exists():
        raise FileExistsError(f'Dossier déjà présent / Folder already exists: {destination}')
    outputs = {}
    # FR : L’ordre des pages puis des blocs conserve l’ordre des fragments de la leçon.
    # EN: Page order followed by block order preserves lesson fragment ordering.
    # FR : Les traductions sous docs/en sont lues par les personnes, pas exécutées deux fois.
    # EN: Translations under docs/en are read by people, not executed a second time.
    for page in sorted((ROOT / "docs/construction").glob("*.md")):
        for name, fragment in BLOCK.findall(page.read_text(encoding="utf-8")):
            outputs.setdefault(name, []).append(fragment)
    if not outputs:
        raise ValueError('Aucune recette trouvée / No recipes found')
    targets = {}
    # FR : Valider tous les noms avant de créer le dossier ou le premier fichier.
    # EN: Validate every name before creating the folder or writing the first file.
    for name in outputs:
        target = (destination / name).resolve()
        if (PureWindowsPath(name).drive or "\\" in name
                or not target.is_relative_to(destination) or target == destination):
            raise ValueError(f'Chemin de recette invalide / Invalid recipe path: {name}')
        targets[name] = target
    destination.mkdir(parents=True, exist_ok=False)
    for name, fragments in outputs.items():
        target = targets[name]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(fragments) + "\n", encoding="utf-8")
    # FR : Utiliser le même Python que le contrôleur ; garder les erreurs visibles.
    # EN: Use the checker's Python interpreter; keep recipe failures visible.
    for recipe in ("fabrique.py", "dynamique.py"):
        subprocess.run([sys.executable, recipe], cwd=destination, check=True)
    # FR : Comparer le texte complet livré, notamment les commentaires et unités.
    # EN: Compare complete delivered text, including comments and units.
    for src in sorted((ROOT / "src/SW233").rglob("*")):
        if src.is_file():
            name = src.relative_to(ROOT)
            if (destination / name).read_text(encoding="utf-8") != src.read_text(encoding="utf-8"):
                raise ValueError(f"Reconstruction différente / Reconstruction differs: {name}")
    for recipe in (
        "tools/panel.py", "tools/crew.py", "tools/livery.py", "tools/airframe_geometry.py",
        "tools/aileron_geometry.py"
    ):
        reconstructed = destination / recipe
        if not reconstructed.is_file():
            raise ValueError(f"Recette absente / Missing tutorial recipe: {recipe}")
        # FR : L’arbre syntaxique ignore le formatage et les commentaires Python.
        # EN: The syntax tree ignores Python formatting and comments.
        # FR : Il compare le programme ; relire les commentaires séparément.
        # EN: It compares the program; review comments separately.
        lesson_ast = ast.parse(reconstructed.read_text(encoding="utf-8-sig"))
        source_ast = ast.parse((ROOT / recipe).read_text(encoding="utf-8-sig"))
        if ast.dump(lesson_ast) != ast.dump(source_ast):
            raise ValueError(f"Recette différente / Recipe differs from lesson: {recipe}")
    print(f"Reconstruction vérifiée / Reconstruction verified: {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("nouveau_dossier", type=Path)
    rebuild(parser.parse_args().nouveau_dossier.resolve())
