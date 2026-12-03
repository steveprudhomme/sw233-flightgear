"""FR : Publier le profil DITA local en LaTeX et PDF, sans conversion silencieuse.
EN: Publish the local DITA profile as LaTeX and PDF, without silent conversion.
"""

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://github.com/steveprudhomme/sw233-flightgear/blob/"


def escape(text):
    """FR : Garder les caractères du texte hors des commandes TeX.
    EN: Keep text characters outside TeX commands.
    """
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in text or "")


class Renderer:
    """FR : Refuser tout élément non pris en charge afin de préserver le contenu.
    EN: Reject unsupported elements to preserve content.
    """

    def __init__(self, language, revision):
        self.language, self.revision, self.path = language, revision, None

    def children(self, element):
        return escape(element.text) + "".join(
            self.node(child) + escape(child.tail) for child in element
        )

    def node(self, element):
        tag = element.tag
        if tag == "codeblock":
            text = element.text or ""
            if r"\end{Verbatim}" in text:
                raise ValueError("Unsupported verbatim terminator")
            return (
                "\n\\begin{Verbatim}[fontsize=\\small,breaklines=true]\n"
                + text
                + "\n\\end{Verbatim}\n"
            )
        if tag == "xref":
            target = (self.path.parent / element.attrib["href"]).resolve()
            if not target.is_relative_to(ROOT) or not target.is_file():
                raise ValueError(f"Invalid target: {target}")
            label = self.children(element)
            if target.suffix == ".dita":
                return r"\hyperref[" + ET.parse(target).getroot().attrib["id"] + "]{" + label + "}"
            url = (
                BASE
                + quote(self.revision, safe="")
                + "/"
                + quote(target.relative_to(ROOT).as_posix())
            )
            return r"\href{" + url + "}{" + label + "}"
        if tag == "title":
            return r"\subsection*{" + self.children(element) + "}\n"
        if tag == "simpletable":
            rows = []
            for row in element:
                cells = [self.children(cell) for cell in row]
                if row.tag == "strow":
                    cells[0] = r"\texttt{" + cells[0] + "}"
                if row.tag == "sthead":
                    cells = [r"\textbf{" + cell + "}" for cell in cells]
                rows.append(" & ".join(cells) + r" \\ \hline" + "\n")
            return (
                r"\begin{longtable}{|>{\raggedright\arraybackslash}p{0.19\linewidth}|>{\raggedright\arraybackslash}p{0.29\linewidth}|>{\raggedright\arraybackslash}p{0.40\linewidth}|}\hline"
                + "\n"
                + "".join(rows)
                + "\\end{longtable}\n"
            )
        if tag == "steps":
            return "\\begin{enumerate}\n" + self.children(element) + "\\end{enumerate}\n"
        if tag == "step":
            return "\\item " + self.children(element) + "\n"
        labels = {
            "prereq": ("Avant de commencer", "Before you start"),
            "context": ("Portée", "Scope"),
            "result": ("Résultat attendu", "Expected result"),
            "tasktroubleshooting": ("Dépannage", "Troubleshooting"),
            "postreq": ("Étape suivante", "Next step"),
        }
        if tag in labels:
            label = labels[tag][self.language == "en"]
            return r"\subsection*{" + label + "}\n" + self.children(element)
        if tag in {"p", "shortdesc"}:
            return self.children(element) + "\n\n"
        if tag in {"conbody", "taskbody", "refbody", "section", "info", "cmd"}:
            return self.children(element)
        raise ValueError(f"Élément non pris en charge / Unsupported element: {tag}")

    def render(self):
        folder = ROOT / "docs/dita" / self.language
        mapping = ET.parse(folder / "manual.ditamap").getroot()
        body = []
        for ref in mapping.findall("topicref"):
            self.path = folder / ref.attrib["href"]
            topic = ET.parse(self.path).getroot()
            body.append(
                r"\clearpage\section{"
                + escape(topic.findtext("title"))
                + "}"
                + r"\label{"
                + topic.attrib["id"]
                + "}\n"
            )
            body.extend(self.node(child) for child in topic if child.tag != "title")
        fr = self.language == "fr"
        title = "Manuel SW233" if fr else "SW233 manual"
        subtitle = "Premiers sujets structurés" if fr else "Initial structured topics"
        scope = (
            "Ce document contient les quatre premiers sujets du manuel DITA. "
            "Il explique les parcours, la préparation du paquet et les options du lanceur. "
            "Les ateliers illustrés restent disponibles par les liens du premier chapitre. "
            "Ils ne sont pas reproduits intégralement ici. "
            "Cette édition vise les contributeurs qui savent utiliser un terminal."
            if fr
            else "This document contains the first four DITA manual topics. "
            "It explains reading paths, package preparation and launcher options. "
            "The illustrated workshops remain available through the first chapter links. "
            "They are not reproduced in full here. "
            "This edition is for contributors who can use a terminal."
        )
        limits = (
            "Les liens soulignés ouvrent les sources en ligne ou un chapitre du PDF. "
            "La langue et les signets sont présents. "
            "Ce PDF ne possède pas de structure balisée PDF/UA. "
            "Aucune conformité WCAG ou PDF/UA n’est annoncée. "
            "Le contrôle visuel ne remplace pas un essai avec un lecteur."
            if fr
            else "Underlined links open online sources or a PDF chapter. "
            "Language metadata and bookmarks are present. This PDF has no PDF/UA tagged structure. "
            "No WCAG or PDF/UA conformance is claimed. "
            "Visual review does not replace a reader trial."
        )
        preamble = (
            r"""\documentclass[12pt,letterpaper]{article}
\usepackage[margin=23mm]{geometry}
\usepackage{fontspec}
\setmainfont{TeX Gyre Heros}
\setmonofont{Latin Modern Mono}
\usepackage[LANGUAGE]{babel}
\usepackage{longtable,array,fvextra}
\usepackage[unicode,pdfborder={0 0 1},pdfborderstyle={/S/U/W 0.6}]{hyperref}
\hypersetup{pdftitle={TITLE},pdfauthor={SW233 contributors},pdflang={LOCALE},
linkbordercolor={0 0 0},urlbordercolor={0 0 0}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{7pt}
\setlength{\emergencystretch}{3em}
\renewcommand{\arraystretch}{1.35}
\begin{document}
""".replace("LANGUAGE", "french" if fr else "english")
            .replace("TITLE", title)
            .replace("LOCALE", "fr-CA" if fr else "en-CA")
        )
        return (
            preamble
            + "{\\LARGE\\bfseries "
            + title
            + "}\n\n{\\large "
            + subtitle
            + "}\n\n"
            + escape(scope)
            + "\n\n"
            + escape(limits)
            + "\n\n\\tableofcontents\n"
            + "".join(body)
            + "\\end{document}\n"
        )


def build(output, revision):
    """FR : Compiler deux fois pour résoudre les signets et le sommaire.
    EN: Compile twice to resolve bookmarks and contents.
    """
    if not re.fullmatch(r"[0-9a-fA-F]{7,40}", revision):
        raise ValueError("Empreinte Git requise / Git commit hash required")
    engine = shutil.which("xelatex")
    if not engine:
        raise ValueError("XeLaTeX requis / XeLaTeX required")
    output.mkdir(parents=True, exist_ok=True)
    results = {}
    for language in ("fr", "en"):
        name = "manuel-" + language
        source = output / (name + ".tex")
        source.write_text(Renderer(language, revision).render(), encoding="utf-8")
        for _ in range(2):
            subprocess.run(
                [
                    engine,
                    "-no-shell-escape",
                    "-interaction=nonstopmode",
                    "-halt-on-error",
                    source.name,
                ],
                cwd=output,
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
            )
        log = (output / (name + ".log")).read_text(encoding="utf-8", errors="replace")
        if any(
            marker in log
            for marker in ("Overfull \\hbox", "Missing character:", "undefined references")
        ):
            raise ValueError("Défaut de rendu / Rendering defect: " + name)
        results[language] = {
            "tex": source.name,
            "pdf": name + ".pdf",
            "pdf_sha256": hashlib.sha256((output / (name + ".pdf")).read_bytes()).hexdigest(),
        }
    (output / "build.json").write_text(
        json.dumps(
            {
                "source_revision": revision,
                "outputs": results,
                "scope": "Initial four DITA topics; workshops linked, not reproduced",
                "engine": subprocess.check_output([engine, "--version"], text=True).splitlines()[0],
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "build/manual-pdf")
    parser.add_argument(
        "--revision", required=True, help="Révision Git publiée / Published Git revision"
    )
    args = parser.parse_args()
    try:
        print(json.dumps(build(args.output.resolve(), args.revision), indent=2))
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, "PDF impossible / PDF build failed: " + str(error) +
                    "\nConsulter le journal TeX du dossier de sortie / Read the output TeX log.\n")
