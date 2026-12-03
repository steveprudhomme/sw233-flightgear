# Publish the manual from DITA

[Français](README.md) · [Sources and grammars](../README.en.md)

**Audience:** contributors who can use a terminal.
**Goal:** produce four formats from one DITA map with one command per language.

## Read the editions

| Format | Français | English |
|---|---|---|
| PDF | [Manuel](../published/fr/pdf/manual-fr.pdf) | [Manual](../published/en/pdf/manual-en.pdf) |
| Local HTML | [Sommaire](../published/fr/html5/index.html) | [Contents](../published/en/html5/index.html) |
| GNU Info | [Manuel Info](../published/fr/info/manual.info) | [Info manual](../published/en/info/manual.info) |
| man | [Commande de publication](../published/fr/man/sw233-manual.1) | [Publication command](../published/en/man/sw233-manual.1) |

Download the language folder to read HTML offline. Keep its images and style sheets.
Each `man` folder also contains `sw233-package.1` and `sw233-launch.1`.
These names identify reference pages, not new executable commands.

## Understand the scope

Each map contains seven topics. The four topics from the previous PDF are retained.
Three topics add an illustration, the package command and the publication command.
Workshops remain available through GitHub links. Their full content is not yet converted to DITA.
Workshop links need Internet access. Included topics, images and navigation remain local.

PDF uses DITA-OT PDF2 and Apache FOP. HTML uses DITA-OT HTML5.
DITA command references supply the roff pages.
The converter produces Texinfo, then `texi2any --info` produces GNU Info.
Texinfo is an intermediate format here: no TeX or LaTeX engine runs.

## Prepare the tools

- Python 3.11 or later and PowerShell, for project XML checks.
- The intact [official DITA 1.3 grammars](../README.en.md).
- Java 17 or later and [DITA-OT 4.3.5](https://github.com/dita-ot/dita-ot/releases/tag/4.3.5).
- Texinfo, GNU Info and groff, to produce and read terminal formats.

This build uses Ubuntu 24.04 in WSL, Java 17, Texinfo 7.1 and groff 1.23.0.
DITA-OT 4.3.5 includes Apache FOP 2.11. The [provenance file](toolchain.json) records the archive and its fingerprint.
These versions identify checked tools; they are not claimed as the latest versions.
On Windows, `--wsl Ubuntu` runs the engines in that existing distribution.
Without this option, engines must be directly available on the computer.

## Build an edition

At the project root, adapt both tool paths. Choose an output folder that does not exist.
Revision `c4c8b25` fixes GitHub destinations for linked guides; it does not replace local DITA sources.

Français:

```powershell
python -m tools.manual_pdf --language fr --output "build/manual-fr" --dita-home "D:/SW233-work/docs-70/toolkit/dita-ot-4.3.5" --grammars "D:/SW233-work/docs-61/grammars" --revision c4c8b25 --wsl Ubuntu
```

English:

```powershell
python -m tools.manual_pdf --language en --output "build/manual-en" --dita-home "D:/SW233-work/docs-70/toolkit/dita-ot-4.3.5" --grammars "D:/SW233-work/docs-61/grammars" --revision c4c8b25 --wsl Ubuntu
```

**Expected result:** `COMPLETE`, `publication.json` and `pdf`, `html5`, `man`, `info`, `source` and `logs` folders.
These folders are under `fr` or `en`. `--language all` produces both languages in one run.
The historical `tools.manual_pdf` command is retained. It now produces all requested formats.
An existing output is rejected. A failure retains `INCOMPLETE` and does not create `COMPLETE`.
Logs and fingerprints support build verification. Internal dates can change PDF bytes.

## Check the publication

1. Read the XML report. Distinguish well-formed XML from validation against official DTDs.
2. Open each PDF. Check accents, commands, bookmarks, links and the image with its caption.
3. Disable browser networking. Open `html5/index.html`, follow local links and use the keyboard.
4. In a compatible terminal, read the pages and Info manual:

```sh
groff -Kutf8 -Tutf8 -man fr/man/sw233-manual.1
info --file fr/info/manual.info --node Top
```

5. Compare results with the [verification evidence](verification.json).

Run the five focused tests with:

```powershell
python -m unittest discover -s tests -p test_manual_publication.py
```

## Change the sources

Change FR/EN topics together, then rebuild. Do not edit published files directly.
Maps are `docs/dita/fr/manual.ditamap` and `docs/dita/en/manual.ditamap`.
Source illustrations are in `docs/dita/assets`. Each image requires a description and caption.
PDF styling is in `publishing/pdf`. HTML styling is in `publishing/manual.css`.
The man conversion requires synopsis, options and examples sections in command references.
The Info converter rejects unknown elements to prevent silent content loss.

## Solve a problem

| Symptom | Action |
|---|---|
| Folder already exists | Choose a new output folder. |
| Missing DITA-OT or different version | Check `--dita-home` and the 4.3.5 archive. |
| Engine failure | Read the format log under `logs`. |
| Missing HTML image or page | Restore the local resource and rebuild. |
| Unknown Info element | Add a tested conversion before publishing that element. |
| Workshop link unavailable | Check Internet access and the selected GitHub revision. |

## Limits

DTD validation does not establish the quality of all content.
The PDF is not PDF/UA tagged. No complete WCAG, STE or ISO audit or beginner trial is claimed.
The tutorial retains its age-10 reading target; this technical page is for contributors.
Full workshop conversion remains separate work.
