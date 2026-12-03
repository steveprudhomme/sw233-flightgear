# Initial manual topics in DITA 1.3

[Français](README.md) · English · [Manual](../en/README.md)

**Audience:** contributors who can use a terminal.
**Goal:** check the manual’s initial XML topics against official OASIS grammars.
**Before starting:** have Python 3.11 or later, PowerShell and the project sources available.

## Understand the three levels

Diátaxis organizes reader needs: learn, complete a task, look up and understand.
DITA 1.3 supplies XML topic types and maps that group topics.
Publication then transforms these sources into pages or a document to read.

| Element | Role in this first batch |
|---|---|
| `concept` topic | Explain the package and orient the reader |
| `task` topic | Give prerequisites, steps, results and troubleshooting for a procedure |
| `reference` topic | Describe launcher options |
| `map` | Connect topics in a reading order |
| DTD | Check permitted XML structure; DTD means document type definition |

A DITA type does not automatically match just one Diátaxis need.
For example, a task can serve in a tutorial or a how-to guide.
A well-organized Markdown page is not, by itself, a DITA document.

## Open the sources

| Content | Français | English |
|---|---|---|
| Manual map | [Carte française](fr/manual.ditamap) | [English map](en/manual.ditamap) |
| Paths by need | [Parcours](fr/parcours-manuel.dita) | [Paths](en/parcours-manuel.dita) |
| Package explanation | [Comprendre](fr/comprendre-paquet.dita) | [Understand](en/comprendre-paquet.dita) |
| Build procedure | [Préparer](fr/preparer-paquet.dita) | [Prepare](en/preparer-paquet.dita) |
| Launcher options | [Options](fr/options-lanceur.dita) | [Options](en/options-lanceur.dita) |

This first batch contains sixteen XML files, forming eight pairs.
Text is fully translated within this scope. Commands and identifiers remain identical.
Markdown guides remain available. A link to a Markdown guide does not mean that guide has been converted.
The [topic manifest](topics.json) records pairs and fingerprints of the reviewed source pages.

## Obtain the official grammars

The check uses **OASIS DITA 1.3, Part 2 Technical Content Edition with Errata 02**, dated 19 June 2018.
The [official specification](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/dita-v1.3-errata02-os-part2-tech-content-complete.html) supplies the grammars.
Grammars remain unchanged and outside Git tracking. The [provenance file](grammars.json) records their address and fingerprints.

From PowerShell, at the project root:

1. If the chosen folder already exists, choose another name.
2. Create the working folder:

```powershell
$ditaWork = "build/dita-validation"
New-Item -ItemType Directory -Path $ditaWork
```

3. Download the official archive:

```powershell
$ditaArchive = Join-Path $ditaWork "grammars.zip"
Invoke-WebRequest -Uri "https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/dita-v1.3-errata02-os-part2-tech-content-complete-grammars.zip" -OutFile $ditaArchive
```

4. Check the archive fingerprint:

```powershell
if ((Get-FileHash -LiteralPath $ditaArchive -Algorithm SHA256).Hash.ToLowerInvariant() -ne "ace3aca803e8141feeaef180bc7dfdbb1744e7f5f776be45499194f03724c31b") {
    throw "Archive différente / Different archive"
}
```

5. If the fingerprint matches, extract the archive:

```powershell
Expand-Archive -LiteralPath $ditaArchive -DestinationPath (Join-Path $ditaWork "grammars")
```

**Expected result:** the extracted folder includes `dtd/technicalContent/dtd/task.dtd` and the modules it references.
Do not modify a grammar to make an invalid topic pass.

## Validate the files

Run the check from the project root:

```powershell
python -m tools.dita_check --grammars "$ditaWork/grammars" --report "$ditaWork/validation.json"
```

**Expected result:** `DITA : 16 fichiers / files; 8 paires / pairs`.
The JSON report records topic fingerprints, the edition, engine and validation limitations.

The check first compares all 127 files in the official DTD copy.
It checks languages, local links, pairs, top-level identifiers and command blocks.
It then asks the .NET XML engine supplied with PowerShell to validate each file against its DTD.
DTD resolution uses only the verified grammar folder, without network access.
The procedure requires no additional Python XML library.

## Correct a failure

| Symptom | Action |
|---|---|
| Grammar differs | Check the official archive and extract it again into a new folder. |
| DITA review required | Compare the changed Markdown page and both DITA topics before updating their fingerprint. |
| Command differs | Compare both languages and restore the same command. |
| Invalid local link | Correct the path or add the expected target. |
| XML element rejected | Read the named element and its definition in the OASIS specification. |
| PowerShell not found | Install PowerShell or make its command accessible from the terminal. |

The check does not automatically correct files.
Keep French, English and corresponding Markdown pages in the same change.

## Results and limitations

The [first-batch report](validation.json) records sixteen files accepted by the official DTDs.
Two negative trials confirm rejection of a step without a command and an unknown element in a map.
These results cover structure and the named checks; they do not establish complete content quality.

Full manual conversion remains pending. An [initial bilingual PDF](../pdf/README.en.md) is available. The four formats are available in the [DITA publication guide](publishing/README.en.md).
Publication must handle Markdown links and retain entry points in both languages.
Then check language, headings, keyboard access, contrast, narrow screens and an activity with a beginner.
WCAG, plain-language, STE and ISO requirements remain separate from XML validation.
The tutorial retains its age-10 reading target.

## Find the references

OASIS sections describe [concept](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/archSpec/technicalContent/dita-concept-topic.html),
[strict task](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/archSpec/technicalContent/dita-task-topic.html)
and [reference](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/archSpec/technicalContent/dita-reference-topic.html).
The [project guide](../en/guide-redaction.md) states the writing rules to retain.
