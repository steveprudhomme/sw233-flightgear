# Read and rebuild the PDF manual

[Français](README.md) · [Online manual](../en/README.md)

**Audience:** contributors who can use a terminal.
**Goal:** read the initial topics offline or rebuild their PDF.

## Read the manual

- [English manual — PDF, 5 pages](manuel-en.pdf)
- [Manuel français — PDF, 5 pages](manuel-fr.pdf)
- [English LaTeX source](manuel-en.tex)
- [French LaTeX source](manuel-fr.tex)

The PDF contains four topics: reading paths, package preparation, launcher options and the package explanation.
The illustrated workshops are available through links. They are not reproduced in full in this initial PDF.
External links need Internet access. Internal links and the contents work within the PDF.

![English page showing the six launcher options in a readable table.](apercu-en.png)

*Figure 1 — Options keep both hyphens. The table separates the expected value from its limitation.*

## Rebuild both languages

**Requirements:** Python 3.11 or later, PowerShell and XeLaTeX on the command search path.
This edition uses the existing TeX Live 2026 installation. No additional distribution was installed.
Required packages are `geometry`, `fontspec`, `babel`, `longtable`, `array`, `fvextra` and `hyperref`.
The fonts are TeX Gyre Heros and Latin Modern Mono.

1. At the project root, open PowerShell.
2. Follow the [DITA guide](../dita/README.en.md) to obtain the official grammars.
3. Validate the sources:

```powershell
python -m tools.dita_check --grammars "build/dita-validation/grammars"
```

4. Generate the LaTeX sources and PDFs:

```powershell
python -m tools.manual_pdf --output "build/manual-pdf" --revision ed03433
```

**Expected result:** two `.tex` files, two PDFs and `build.json` in the selected folder.
The program runs XeLaTeX twice. It rejects unsupported DITA elements, missing characters and horizontal overflow.
The output folder is reserved for this build: files with the same names are replaced.

Revision `ed03433` fixes the GitHub destinations of Markdown links.
For a new edition, choose a published revision containing the linked pages.
Local DITA sources supply the text. The [verification record](verification.json) stores their fingerprints.
Internal PDF dates can vary between builds; identical bytes are not guaranteed.
To change the text, edit the FR/EN DITA topics, then rebuild. The delivered `.tex` files are generated.

## Solve a problem

| Symptom | Action |
|---|---|
| XeLaTeX is missing | Make the TeX installation command available in the terminal. |
| A TeX package is missing | Read the compilation log and install the named package through your distribution. |
| A DITA element is rejected | Extend the converter and check its output before using that element. |
| A GitHub link is missing | Check that the published revision contains the linked page. |
| Accents are incorrect | Check source UTF-8 encoding, then compare extracted text and every page. |

## Checks and limitations

All five pages in each language were rendered and visually reviewed.
The commands and six options were found exactly in extracted text.
External links point to the correct FR/EN files. Bookmarks and contents are present.
Compilation reports no missing characters or horizontal overflow.

The PDF has declared language metadata and selectable text. It has no PDF/UA tagged structure.
No PDF/UA, WCAG, screen reader audit or beginner trial was performed.
The Markdown manual remains available as another reading format.
Complete workshop conversion and accessible publication remain future work.
