# Install and launch SW233

[Français](INSTALL.md) · English

## Prepare

Install FlightGear and its data, Python 3.11 or later, and scenery for CYJN (Saint-Jean-sur-Richelieu).
The package includes neither FlightGear nor scenery.
Windows with FlightGear 2024.1.7 has been checked. Native FlightGear testing on Linux remains pending.

Open PowerShell **at the repository root**, where README.md and tools are located.
In File Explorer, open this folder, type `powershell` in the address bar and press Enter.
The example paths match Steve’s installation. Adapt them for another computer.

## Build a new package

```powershell
python -m pip install Pillow==12.0.0
python tools/package.py --output "build/SW233 pret a voler"
```

The folder contains Aircraft/SW233, generated textures, the licence, a manifest and two launcher entry points.
An existing destination is rejected. Choose a new output name for each version.
After building, **the entire folder can be moved**. Keep the launcher beside Aircraft and manifest.json.

## Check paths without starting

```powershell
python "build/SW233 pret a voler/launch.py" `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Users/steve/FlightGear/Downloads/fgdata_2024_1" `
  --scenery "C:/Users/steve/FlightGear/Downloads/TerraSync" `
  --check
```

The check verifies package fingerprints, required resources, the executable, fgdata’s defaults.xml and version files,
CYJN thresholds and the presence of terrain in the area.
It does not prove the entire scenery is complete. Inspect the landscape after starting.
It downloads nothing and does not repair files automatically.

## Start

Remove **--check** from the previous command. The aircraft starts **on the ground** at CYJN,
with no wind and a fixed demonstration date for comparable lighting.
No automatic flight controls are enabled. The launcher displays the exact package path and FlightGear command.

For a flight check, add **--mode air** to start at 5,000 ft and 60 kt, with no imposed trim or autopilot.
The glider does not take off by itself from the ground.

The Windows entry point **start-sw233.cmd** accepts the same arguments and also requires Python in PATH.
Example from another directory after moving the package:

```powershell
& "C:/Mon dossier/SW233/start-sw233.cmd" `
  --fgfs "C:/Program Files/FlightGear 2024.1/bin/fgfs.exe" `
  --fg-root "C:/Mon dossier/fgdata" `
  --scenery "C:/Mon dossier/TerraSync" --check
```

These last three folders are examples. Replace them with actual paths.
Double-clicking without arguments does not configure the installation. Use a terminal to read errors.
The [illustrated tutorial, workshop 12 (French)](docs/construction/12-installation.md) explains each step.

## Checks in FlightGear

- Check the CYJN runway and terrain, then the instrument panel textures.
- Open **SW233 → Occupants et centrage** with the aircraft stopped on the ground.
- Try solo, two-seat and Restore settings. Top-row number keys and a decimal point have been validated.
  Numeric keypad behaviour remains tracked under AUD-01d.
- Check the usual FlightGear elevator, aileron, rudder and spoiler controls.
  The launcher does not replace joystick assignments.

## Troubleshooting

| Message or symptom | Action |
|---|---|
| Python/PIL not found | Check Python, then install Pillow to build the package. A built package does not need Pillow to start. |
| Destination already exists | Choose a new output folder. There is no automatic overwrite. |
| Missing or changed file | Rebuild from source. Do not edit fingerprints to hide the issue. |
| Executable not found | Provide the full path to fgfs.exe, not a shortcut. |
| defaults.xml/version missing | Select the FlightGear data root, not its Aircraft directory. |
| CYJN terrain missing | Install the area in the specified scenery folder, then run --check again. |
| Ocean despite a successful check | Check the scenery path actually loaded and complete the terrain. One tile does not certify the whole area. |
| Old version displayed | Read the verified package path and close the old session to avoid confusion. |

## Development and test benches

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m ruff check .
python tools/check_workbook.py build/livre-verifie
```

On Linux, use `.venv/bin/python`. This instruction does not claim native FlightGear testing on Linux.
Standalone JSBSim is pinned in requirements-dev.txt. Its version may differ from the embedded engine.
See [validation (French)](docs/validation.md).

The HTTP server is disabled by default. For a dedicated local test bench, add **--http-port 18099** and follow workshop 12.
Manifest fingerprints detect changes; they are not an authenticity signature.
The source_revision field records the base commit when packaging.
Identify a package built from modified files by its fingerprints, not just that commit.

## Add a thumbnail and preview

From the repository root, build a new folder using a native JPEG capture:

```powershell
python tools/package.py --output build/avec-apercu --preview notes/selecteur/exterior.jpg
```

The file must exist and be at least 1024 × 600 pixels. The builder does not download an image.
Without --preview, it creates a usable package without preview references.
[Workshop 13 (French)](docs/construction/13-selecteur.md) explains capture, optional download of the published reference,
and verification in the launcher.
The package with images is available in [selecteur-15](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/selecteur-15).
The declared minimum is the tested version, 2024.1.7. No earlier compatibility is claimed.

The [enveloppe-16 package](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/enveloppe-16)
replaces the preview and corrects the cockpit enclosure.
Install it in a new folder. Launch commands remain those in this guide.
See [details and limits (French)](docs/construction/14-enveloppe.md).

The next geometry version is [panneaux-17](https://github.com/steveprudhomme/sw233-flightgear/releases/tag/panneaux-17).
Install it in a new folder using the same launch commands.
See [panels, fixed outlines and limits (French)](docs/construction/15-panneaux.md).
