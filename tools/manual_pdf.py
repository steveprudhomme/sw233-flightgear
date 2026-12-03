"""FR : Publier DITA en PDF, HTML5, man et GNU Info, sans LaTeX.
EN: Publish DITA as PDF, HTML5, man and GNU Info, without LaTeX.
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

from tools.dita_check import check as check_dita

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/dita"
BASE = "https://github.com/steveprudhomme/sw233-flightgear/blob/"


def text(element):
    return "".join(element.itertext()).strip()


class Engines:
    """FR : Transmettre des arguments séparés ; ne pas composer de commande shell.
    EN: Pass separate arguments; do not compose shell commands.
    """

    def __init__(self, dita_home, wsl=None):
        self.home = dita_home.resolve()
        self.wsl = wsl
        if not (self.home / "bin/dita").is_file():
            raise ValueError("DITA-OT absent / Missing DITA-OT")

    def path(self, path):
        path = Path(path).resolve()
        if self.wsl:
            return "/mnt/" + path.drive[0].lower() + path.as_posix()[2:]
        return str(path)

    def run(self, args, log=None):
        prefix = ["wsl", "-d", self.wsl, "--"] if self.wsl else []
        result = subprocess.run(prefix + args, capture_output=True)
        data = result.stdout + result.stderr
        if log:
            Path(log).write_bytes(data)
        if result.returncode:
            detail = data.decode("utf-8", errors="replace")[-2500:]
            raise ValueError("Moteur en échec / Engine failed: " + detail)
        return data.decode("utf-8", errors="replace")

    def dita(self, args, log=None):
        command = (
            ["bash", self.path(self.home / "bin/dita")]
            if self.wsl
            else [str(self.home / "bin" / ("dita.bat" if os.name == "nt" else "dita"))]
        )
        return self.run(command + args, log)


def prepare_sources(language, target, revision):
    """FR : Aplatir les dépendances locales ; garder les ateliers comme liens en ligne.
    EN: Flatten local dependencies; retain workshops as online links.
    """
    target.mkdir()
    mapping = ET.parse(SOURCE / language / "manual.ditamap").getroot()
    topics = []
    assets = target / "assets"
    assets.mkdir()
    for ref in mapping.findall("topicref"):
        original = SOURCE / language / ref.attrib["href"]
        topic = ET.parse(original).getroot()
        for node in topic.iter():
            href = node.get("href")
            if not href:
                continue
            parsed = urlsplit(href)
            if parsed.scheme:
                continue
            linked = (original.parent / unquote(parsed.path)).resolve()
            if not linked.is_relative_to(ROOT) or not linked.is_file():
                raise ValueError("Lien absent / Missing link: " + href)
            if node.tag == "image":
                shutil.copyfile(linked, assets / linked.name)
                node.set("href", "assets/" + linked.name)
            elif linked.suffix == ".md":
                node.set("href", BASE + revision + "/" + quote(linked.relative_to(ROOT).as_posix()))
                node.set("scope", "external")
                node.set("format", "html")
            elif linked.suffix == ".dita":
                node.set("href", linked.name + ("#" + parsed.fragment if parsed.fragment else ""))
        write_xml(target / original.name, topic)
        topics.append(topic)
    write_xml(target / "manual.ditamap", mapping)
    return topics


def write_xml(path, root):
    kind = root.tag
    public = {"concept": "Concept", "task": "Task", "reference": "Reference", "map": "Map"}[kind]
    ET.indent(root, space="    ")
    declaration = f'<!DOCTYPE {kind} PUBLIC "-//OASIS//DTD DITA {public}//EN" "{kind}.dtd">'
    path.write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        + declaration
        + "\n"
        + ET.tostring(root, encoding="unicode")
        + "\n",
        encoding="utf-8",
    )


def texinfo_escape(value):
    return value.replace("@", "@@").replace("{", "@{").replace("}", "@}")


class InfoWriter:
    """FR : Transformer les éléments utilisés, sans perdre un élément inconnu.
    EN: Transform used elements without dropping unknown elements.
    """

    def __init__(self, topics, language):
        self.topics, self.language = topics, language
        self.ids = {node.attrib["id"] for node in topics}

    def children(self, node):
        return texinfo_escape(node.text or "") + "".join(
            self.node(child) + texinfo_escape(child.tail or "") for child in node
        )

    def node(self, node):
        tag = node.tag
        if tag == "prolog":
            return ""
        if tag == "title":
            return "\n@section " + self.children(node) + "\n"
        if tag == "codeph":
            return "@code{" + self.children(node) + "}"
        if tag == "codeblock":
            return "\n@example\n" + texinfo_escape(node.text or "") + "\n@end example\n"
        if tag == "xref":
            href = node.attrib["href"]
            label = self.children(node)
            if urlsplit(href).scheme:
                return "@uref{" + texinfo_escape(href) + "," + label + "}"
            target = ET.parse(self.folder / urlsplit(href).path).getroot().attrib["id"]
            return "@ref{" + target + ",," + label + "}"
        if tag == "simpletable":
            count = len(node[0])
            lines = ["\n@multitable @columnfractions " + " ".join([str(1 / count)] * count)]
            for row in node:
                prefix = "@headitem " if row.tag == "sthead" else "@item "
                lines.append(prefix + " @tab ".join(self.children(cell) for cell in row))
            return "\n".join(lines) + "\n@end multitable\n"
        if tag == "steps":
            return "\n@enumerate\n" + self.children(node) + "\n@end enumerate\n"
        if tag == "step":
            return "\n@item " + self.children(node) + "\n"
        if tag == "fig":
            title = node.findtext("title", "")
            content = "".join(self.node(child) for child in node if child.tag != "title")
            return (
                "\n@quotation\n@strong{"
                + texinfo_escape(title)
                + "}\n"
                + content
                + "\n@end quotation\n"
            )
        if tag == "image":
            alt = text(node.find("alt"))
            stem = str(Path(node.attrib["href"]).with_suffix("")).replace("\\", "/")
            return "\n@image{" + stem + ",,," + texinfo_escape(alt) + ",jpg}\n"
        labels = {
            "prereq": ("Avant de commencer", "Before starting"),
            "context": ("Portée", "Scope"),
            "result": ("Résultat attendu", "Expected result"),
            "postreq": ("Étape suivante", "Next step"),
            "tasktroubleshooting": ("Dépannage", "Troubleshooting"),
        }
        if tag in labels:
            return "\n@section " + labels[tag][self.language == "en"] + "\n" + self.children(node)
        if tag in {"p", "shortdesc"}:
            return self.children(node) + "\n\n"
        if tag in {"conbody", "taskbody", "refbody", "section", "info", "cmd"}:
            return self.children(node)
        raise ValueError("Élément Info inconnu / Unknown Info element: " + tag)

    def write(self, folder, source_folder):
        self.folder = source_folder
        title = "Manuel SW233" if self.language == "fr" else "SW233 manual"
        lines = [
            "\\input texinfo",
            "@documentencoding UTF-8",
            "@documentlanguage " + self.language,
            "@setfilename manual.info",
            "@settitle " + title,
            "@node Top",
            "@top " + title,
            "@menu",
        ]
        lines.extend(
            "* " + node.attrib["id"] + ":: " + texinfo_escape(node.findtext("title"))
            for node in self.topics
        )
        lines.append("@end menu\n")
        for topic in self.topics:
            lines.extend(
                [
                    "@node " + topic.attrib["id"],
                    "@chapter " + texinfo_escape(topic.findtext("title")),
                ]
            )
            lines.extend(self.node(child) for child in topic if child.tag != "title")
        lines.append("@bye\n")
        (folder / "manual.texi").write_text("\n".join(lines), encoding="utf-8")
        shutil.copytree(source_folder / "assets", folder / "assets")
        for topic in self.topics:
            for image in topic.iter("image"):
                description = text(image.find("alt"))
                (folder / Path(image.attrib["href"]).with_suffix(".txt")).write_text(
                    description + "\n", encoding="utf-8"
                )


def roff_escape(value):
    value = value.replace("\\", r"\e").replace("-", r"\-")
    return "\n".join(
        r"\&" + line if line.startswith((".", "'")) else line for line in value.splitlines()
    )


def man_pages(topics, folder, language):
    """FR : Les références de commandes DITA alimentent les rubriques man.
    EN: DITA command references supply the man sections.
    """
    result = []
    for topic in topics:
        meta = topic.find('.//othermeta[@name="man-name"]')
        if meta is None:
            continue
        name = meta.attrib["content"]
        lines = [
            f'.TH "{name.upper()}" "1" "" "SW233" "User Commands"',
            ".SH NAME",
            name + r" \- " + roff_escape(topic.findtext("title")),
            ".SH SYNOPSIS",
            ".nf",
            roff_escape(topic.findtext('.//section[@id="synopsis"]/codeblock')),
            ".fi",
            ".SH DESCRIPTION",
        ]
        for node in topic.findall(".//refbody/section/p"):
            lines.extend([".PP", roff_escape(text(node))])
        lines.append(".SH OPTIONS")
        for row in topic.findall(".//strow"):
            cells = [text(cell) for cell in row]
            lines.extend(
                [
                    ".TP",
                    '.B "' + roff_escape(cells[0]).replace('"', r"\(dq") + '"',
                    roff_escape("; ".join(cells[1:])),
                ]
            )
        lines.extend(
            [
                ".SH EXAMPLES",
                ".nf",
                roff_escape(topic.findtext('.//section[@id="examples"]/codeblock')),
                ".fi",
            ]
        )
        for node in topic.findall('.//section[@id="examples"]/p'):
            lines.extend([".PP", roff_escape(text(node))])
        lines.extend(
            [
                ".SH SEE ALSO",
                "sw233-package(1), sw233-launch(1), sw233-manual(1)",
                ".SH NOTES",
                "Texte issu de DITA." if language == "fr" else "Text generated from DITA.",
            ]
        )
        path = folder / (name + ".1")
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        result.append(path)
    if len(result) != 3:
        raise ValueError("Trois pages man requises / Three man pages required")
    return result


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in {"href", "src"} and value:
                self.targets.append((tag, name, value))


def check_html(folder):
    """FR : Refuser les ressources réseau et les cibles locales manquantes.
    EN: Reject network resources and missing local targets.
    """
    count = 0
    for path in folder.rglob("*.html"):
        parser = Links()
        parser.feed(path.read_text(encoding="utf-8"))
        for tag, attribute, target in parser.targets:
            uri = urlsplit(target)
            if (uri.scheme or uri.netloc) and tag != "a":
                raise ValueError("Ressource réseau / Network resource: " + target)
            if uri.scheme or uri.netloc or not uri.path:
                continue
            linked = (path.parent / unquote(uri.path)).resolve()
            if not linked.is_relative_to(folder.resolve()) or not linked.is_file():
                raise ValueError(f"Lien HTML invalide / Invalid HTML link: {path}: {target}")
        count += 1
    if count < 8:
        raise ValueError("HTML incomplet / Incomplete HTML")
    return count


def build(args):
    """FR : Une sortie neuve ne devient complète qu'après tous les moteurs et contrôles.
    EN: A fresh output becomes complete only after all engines and checks pass.
    """
    output = args.output.resolve()
    if output.exists():
        raise ValueError("Choisir un dossier neuf / Choose a new output folder")
    if not re.fullmatch(r"[0-9a-fA-F]{7,40}", args.revision):
        raise ValueError("Empreinte Git invalide / Invalid Git hash")
    validation = check_dita(args.grammars)
    engines = Engines(args.dita_home, args.wsl)
    version = engines.dita(["--version"]).strip()
    if "4.3.5" not in version:
        raise ValueError("DITA-OT 4.3.5 requis / DITA-OT 4.3.5 required")
    info_version = engines.run(["texi2any", "--version"]).splitlines()[0]
    output.mkdir(parents=True)
    (output / "INCOMPLETE").write_text("Publication in progress / Publication en cours\n")
    report = {
        "dita": version,
        "texinfo": info_version,
        "formatter": "Apache FOP / org.dita.pdf2",
        "latex_used": False,
        "validation": validation,
        "languages": {},
    }
    languages = ("fr", "en") if args.language == "all" else (args.language,)
    for language in languages:
        dest = output / language
        dest.mkdir()
        stage = dest / "source"
        topics = prepare_sources(language, stage, args.revision)
        logs = dest / "logs"
        logs.mkdir()
        for fmt in ("pdf", "html5"):
            target = dest / fmt
            command = [
                "--input",
                engines.path(stage / "manual.ditamap"),
                "--format",
                fmt,
                "--output",
                engines.path(target),
                "--processing-mode=strict",
            ]
            if fmt == "pdf":
                command += [
                    "--pdf.formatter=fop",
                    "--outputFile.base=manual-" + language,
                    "--customization.dir=" + engines.path(SOURCE / "publishing/pdf"),
                ]
            if fmt == "html5":
                command += [
                    "--nav-toc=full",
                    "--args.copycss=yes",
                    "--args.css=" + engines.path(SOURCE / "publishing/manual.css"),
                ]
            engines.dita(command, logs / (fmt + ".log"))
        info_dir, man_dir = dest / "info", dest / "man"
        info_dir.mkdir()
        man_dir.mkdir()
        InfoWriter(topics, language).write(info_dir, stage)
        engines.run(
            [
                "texi2any",
                "--info",
                "--no-split",
                "-I",
                engines.path(info_dir),
                "--output",
                engines.path(info_dir / "manual.info"),
                engines.path(info_dir / "manual.texi"),
            ],
            logs / "info.log",
        )
        info_read = engines.run(
            [
                "info",
                "--file",
                engines.path(info_dir / "manual.info"),
                "--node",
                "Top",
                "--output",
                "-",
            ]
        )
        (logs / "info-reader.txt").write_text(info_read, encoding="utf-8")
        pages = man_pages(topics, man_dir, language)
        for page in pages:
            rendered = engines.run(["groff", "-Kutf8", "-Tutf8", "-man", engines.path(page)])
            page.with_suffix(".txt").write_text(rendered, encoding="utf-8")
        pdf = dest / "pdf" / ("manual-" + language + ".pdf")
        if not pdf.is_file() or not pdf.read_bytes().startswith(b"%PDF-"):
            raise ValueError("PDF absent / Missing PDF")
        html_count = check_html(dest / "html5")
        report["languages"][language] = {
            "pdf": str(pdf.relative_to(output)),
            "html": str((dest / "html5/index.html").relative_to(output)),
            "html_pages": html_count,
            "info": str((info_dir / "manual.info").relative_to(output)),
            "man": [str(page.relative_to(output)) for page in pages],
        }
    report["sha256"] = {
        path.relative_to(output).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in output.rglob("*")
        if path.is_file() and path.name != "INCOMPLETE"
    }
    (output / "publication.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (output / "INCOMPLETE").unlink()
    (output / "COMPLETE").write_text(
        "All requested formats built / Tous les formats demandés produits\n"
    )
    return report["languages"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--language", choices=("fr", "en", "all"), default="all")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--dita-home", required=True, type=Path)
    parser.add_argument("--grammars", required=True, type=Path)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--wsl", help="Distribution WSL facultative / Optional WSL distribution")
    args = parser.parse_args()
    try:
        result = build(args)
    except (ValueError, OSError, ET.ParseError) as error:
        parser.exit(1, "Publication impossible / Publication failed: " + str(error) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
