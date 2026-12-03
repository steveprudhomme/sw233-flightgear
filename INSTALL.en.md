# Install and launch SW233

[Français](INSTALL.md) · English · [Manual](docs/en/README.md)

**Audience:** people who want to try the model on Windows.
**Goal:** build a package, check its paths and open the correct copy in FlightGear.
A package is a folder containing the glider and the files needed to start it.

## Choose a package or the sources

To download a built package, open [GitHub releases](https://github.com/steveprudhomme/sw233-flightgear/releases).
Choose the intended prerelease, read its limitations, then download its SW233 archive under **Assets**.
The **Source code** archives are used to build the package; they do not contain a package ready to launch.
The README working version can be newer than the published archives.

If you use a downloaded package:

1. Extract its entire archive into a new folder.
2. Check that `launch.py`, `manifest.json` and `Aircraft` stay together.
3. Install Python if its command is unavailable. Pillow is not required to start this package.
4. Go to [Check paths without starting](#check-paths-without-starting).

In the following commands, replace `build/SW233 pret a voler` with the actual extracted-folder path.
To build the package from sources, follow the next sections instead.

## Prepare

Have the project sources, Python 3.11 or later, FlightGear and its data files available.
Also install CYJN scenery, at Saint-Jean-sur-Richelieu.
The package supplies neither FlightGear nor scenery.
The [README](README.en.md#prepare-a-first-trial) explains how to obtain the sources.

Windows with FlightGear 2024.1.7 has been checked. Native Linux testing remains pending.

1. In File Explorer, open the folder containing `README.md` and `tools`.
2. In the address bar, type `powershell`.
3. Press Enter.

**Expected result:** PowerShell opens at the project root, meaning its main folder.
The following commands start from that folder.

## Build a new package

1. Install the image tool:

```powershell
python -m pip install Pillow==12.0.0
```

2. If the output folder does not exist, build the package:

```powershell
python tools/package.py --output "build/SW233 pret a voler"
```

If that folder already exists, choose another name in the command.
The program refuses to overwrite an existing destination.

**Expected result:** the folder contains `Aircraft/SW233`, textures, the licence, `manifest.json`, `launch.py` and `start-sw233.cmd`.
The manifest describes the files and helps detect changes.
The launcher is the program that checks the package and opens FlightGear.

To move the package, move its entire folder.
Keep the launcher beside `Aircraft` and `manifest.json`.

## Check paths without starting

The paths below match Steve’s installation. On another computer, replace them with the actual paths.

| Option | Expected folder or file |
|---|---|
| `--fgfs` | The `fgfs.exe` program, not its shortcut |
| `--fg-root` | The FlightGear data folder containing `defaults.xml` and `version` |
| `--scenery` | The scenery folder containing CYJN terrain |

1. Adapt the three paths in the command.
2. Run the check command:

```powershell
python "build/SW233 pret a voler/launch.py" `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --check
```

**Expected result:** the terminal displays `Paquet vérifié / Package verified` with your package path.
It also displays `Scène CYJN détectée / CYJN scenery detected` and the planned command.
The `--check` option prevents FlightGear from opening.

The check examines package files, resources and the presence of terrain near CYJN.
It downloads nothing and does not repair files.
It does not prove that all scenery is complete: inspect the landscape after starting.

## Start

1. If the check succeeds, remove `--check` from the previous command.
2. Run the modified command.
3. Read the package path displayed in the terminal.

**Expected result:** the glider appears on the ground at CYJN.
There is no wind and the demonstration date is fixed, to compare lighting.
No automatic flight controls are enabled. The glider does not take off by itself.

To start in flight, add `--mode air` to the command without `--check`.
The aircraft starts at 5,000 feet and 60 knots, without an autopilot or an imposed trim setting.

On Windows, `start-sw233.cmd` accepts the same options. Python must be accessible from the terminal.
After moving the package, use actual paths in place of these examples:

```powershell
& "C:/Mon dossier/SW233/start-sw233.cmd" `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Mon dossier/fgdata" `
  --scenery "C:/Mon dossier/TerraSync" --check
```

Double-clicking without options does not configure paths. Use the terminal to read errors.
[Illustrated workshop 12 (French)](docs/construction/12-installation.md) explains building and moving the package.
Its screenshots show an older model version.

## Checks in FlightGear

1. Check that the CYJN runway and terrain are present.
2. Check that the instrument-panel images appear.
3. If the aircraft is stopped on the ground, open **SW233 → Occupants et centrage**.
4. Try **Solo 180/0**, **Biplace 180/180** and **Restaurer**, one button at a time.
5. Check the elevator, aileron, rudder and spoiler controls.

The launcher does not replace joystick settings.
To enter a load, use the top-row number keys and a decimal point.
Numeric-keypad behaviour remains tracked under AUD-01d.
The [occupant sheet (French)](docs/construction/11-occupants.md) states the limits of entered values.

## Troubleshooting

The following entries describe symptoms. Exact error wording can differ between tools.

| Message or symptom | Action |
|---|---|
| Python is missing | Check that Python is installed and accessible from the terminal. |
| PIL or Pillow is missing while building | Run the Pillow installation command above. A built package does not need it to start. |
| The destination folder already exists | Choose a new output-folder name. |
| A package file is missing or changed | Rebuild the package from sources. Do not edit fingerprints to hide the problem. |
| The FlightGear program is missing | Give the full path to `fgfs.exe`, not a shortcut. |
| `defaults.xml` or `version` is missing | Choose the FlightGear data root, not its `Aircraft` folder. |
| CYJN terrain is missing | Install the area in the specified scenery folder. Then run the command with `--check` again. |
| Ocean appears despite a successful check | Check the scenery path loaded in FlightGear. Add the missing terrain. |
| An older version appears | Read the path after `Paquet vérifié / Package verified`. Close the older session before starting the intended package. |

If the problem persists, [report a problem](https://github.com/steveprudhomme/sw233-flightgear/issues/new?template=bug_report.md).
Give the version, command used, steps and exact message.

## Development and test benches

This section is for contributors who check the sources.
A test bench is a test procedure with defined conditions.

From the project root, run the following lines in order:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m ruff check .
python tools/check_workbook.py build/livre-verifie
```

If `build/livre-verifie` already exists, choose a new folder for tutorial reconstruction.
On Linux, replace the environment executable with `.venv/bin/python`.
This adaptation does not constitute a native FlightGear test on Linux.

The standalone JSBSim version is pinned in `requirements-dev.txt`. It can differ from the version included in FlightGear.
Consult the [validation methods (French)](docs/validation.md) to interpret results.

The HTTP server is disabled by default.
For a dedicated local test bench, add `--http-port 18099`, then follow workshop 12.
Fingerprints detect a change; they do not prove a package’s authenticity.
The `source_revision` field identifies the base commit at build time.
If the sources were modified, also identify the package by its fingerprints.

## Add a thumbnail and preview

**Before starting:** have a native FlightGear JPEG capture of at least 1024 × 600 pixels.
The image must already exist. The program does not download it.

From the project root, build a new package with the image path:

```powershell
python tools/package.py --output build/avec-apercu --preview notes/selecteur/exterior.jpg
```

If your capture has another name, replace `notes/selecteur/exterior.jpg` in the command.
Without `--preview`, the package remains usable but does not reference a preview image.
[Workshop 13 (French)](docs/construction/13-selecteur.md) shows capture and checking in the launcher.
The declared minimum version is 2024.1.7; earlier compatibility is not claimed.

[Older packages](https://github.com/steveprudhomme/sw233-flightgear/releases) retain their own images and limitations.
Consult the [history](CHANGELOG.md) before comparing their shapes with the working model.

## Scope of this revision

The DOC-60 revision of 3 December 2026 clarifies instructions and preserves launcher options.
Displayed text was compared with sources; commands and local links were reviewed in both languages.
No new launch test or beginner trial is claimed for this documentation revision.

## Read or rebuild the manual

The [FR/EN DITA manual](docs/dita/publishing/README.en.md) provides PDF, local HTML5, man pages and GNU Info.
Its seven topics include an illustrated procedure. Complete workshops remain available separately.
The `python -m tools.manual_pdf` command produces all four formats; follow the guide for required options and tools.
No LaTeX engine is required. This documentation build does not start FlightGear.
