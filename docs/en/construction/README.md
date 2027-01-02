# Build your Schweizer: from measurements to a film

[Français](../../construction/README.md) · English

**Start with an empty folder.** By the end, you will have built both wings, placed the pilot in the model,
connected four instrument needles and seen your glider in FlightGear.
Do not try everything at once. Each sheet has a stopping point where you can close the computer and continue tomorrow.

**Before starting:** on Windows, prepare Python 3.11 or 3.13, FlightGear with its data and, for the final session only, FFmpeg.
[Installation instructions with links (French)](../../atelier.md#1-prépare-ton-établi) remain available.
Copy grey code blocks without their three backticks.
Text after a Python `#` is a note. Keep spaces at the beginning of lines.
Use a decimal point in code: write `0.50`, not `0,50`.

**Translation status:** this contents page is English. Chapters1–33 and the linked quick workshop remain in French.
Chapters34 and35 have English versions linked below. The full book has not yet been translated.

| Session | What you do | What to have before continuing |
|---|---|---|
| [1. Measure](../../construction/01-mesures.md) | Choose a view, read a dimension, convert it, select two pixels and keep a record | A measurement sheet for each dimension, including its limits |
| [2. Build the shell and parts](../../construction/02-maillage.md) | Write a Python recipe joining points; produce **src/SW233/Models/sw233.ac** | Two 7.7724 m half-wings and a string separate from the tube |
| [3. Add weight and lift](../../construction/03-vol.md) | Write instructions producing **src/SW233/sw233.xml** | Six forces or moments; no propeller |
| [4. Connect the model](../../construction/04-configuration.md) | Write **src/SW233/sw233-set.xml** and **src/SW233/Models/sw233-model.xml** | A front seat, twelve animations and a hand-checked conversion |
| [5. Make checklists](../../construction/05-listes.md) | Write **src/SW233/Checklists/sw233.xml** | Four lists you can open, without automatic flight controls |
| [6. Paint](../../construction/06-peinture.md) | Write **tools/panel.py**, place screws and apply the panel image | A painted copy with moving needles |
| [7. Test, film and share](../../construction/07-essais.md) | Assemble the package, load CYJN, read telemetry and recreate the film | A flight another person can repeat |
| [8. Examine balance](../../construction/08-centrage.md) | Calculate moments, check masses in FlightGear and explain elevator authority | Manual calculation, captures and results, including solver failures |
| [9. Understand coordinates](../../construction/09-reperes.md) | Separate datum, drawing and moment reference; test a translation | A diagram, native capture and four comparable experiments |
| [10. Animate the elevator](../../construction/10-profondeur.md) | Read the 23-degree value, separate the surface and check travel limits in FlightGear | Native captures and before/after equilibrium |
| [11. Set occupants](../../construction/11-occupants.md) | Connect a window to masses and read the actual centre of gravity | Independent calculation, solo/two-seat captures and restoration |
| [12. Install and launch](../../construction/12-installation.md) | Build a checked package, move it and launch the correct copy | Paths with spaces, manifest and native captures |
| [13. Present the glider](../../construction/13-selecteur.md) | Prepare metadata, capture and thumbnail | Description and preview checked in the launcher |
| [14. Close the cockpit enclosure](../../construction/14-enveloppe.md) | Repair the sides and check junctions | Native comparisons, measurements and limits |
| [15. Define panels](../../construction/15-panneaux.md) | Incline the windscreen and identify glazing and fixed outlines | Compared captures and updated atlas |
| [16. Compare proportions](../../construction/16-proportions.md) | Measure ratios and distinguish drawing differences from real errors | Figure, decision table and measurement protocol |
| [17. Check references](../../construction/17-references.md) | Identify the variant, separate dimensions from mass stations and prepare a survey | Sourced register, original diagram and form |
| [18. Prepare measurements](../../construction/18-releves.md) | Produce views and limits for ten parts; prepare comparison with a real aircraft | Reproducible dossier; real measurements still pending |

[Illustrated parts atlas](../../construction/atlas-pieces.md).
Animation and part counts quoted in early sessions are historical reference points.

**Open your workbench.** Create an empty *Mon-Schweizer* folder in Documents.
Open it in File Explorer. Type `powershell` in the address bar and press Enter.
All book commands start there. Paste these lines one at a time:

```powershell
New-Item -ItemType Directory src/SW233/Models, src/SW233/Checklists, tools, notes
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install numpy==2.3.5 Pillow==12.0.0 jsbsim==1.2.3
```

To create a file named by a sheet, open Notepad and paste the first block.
Choose **File → Save as**, then **All files**, **UTF-8** and the exact filename.
Show filename extensions in File Explorer: *fabrique.py.txt* is not *fabrique.py*.
When a sheet says “add”, go to the bottom of the same file before pasting the next block.
A blank line between blocks is fine. Do not paste the book’s explanatory sentences into the file.

**Why this order?** The repository and licence came before the aircraft.
A silhouette and flight calculation came before instruments. Early tests produced a drawn replay.
Manuals and photos then guided the second shape, followed by the Pitot tube and string.
The first FlightGear flight revealed an invisible seat and a shell hiding controls.
That is why you build the corrected shape directly.
CYJN scenery, two camera angles, panel grain and the web player followed.
GPL-3.0-only applies to the version you rebuild; earlier MIT versions retain their notice.
[Commits](https://github.com/steveprudhomme/sw233-flightgear/commits/main/) show older versions, but you do not need Git to learn.

**What “from scratch” means here:** you write aircraft files using the book’s blocks, without copying them from an assembled aircraft.
FlightGear, JSBSim and Python are installed tools.
To reproduce the film exactly, the final session reuses and explains the project’s filming tools.
No step requires AI.

## Additional realism workshops

- [19. Glass and reflections](../../construction/19-realisme.md): separate glass, compare in FlightGear and check controls.
- [20. Provisional C-FYLP livery](../../construction/20-livree.md): paint a surface, read letters on both sides and recognize missing references.
- [21. Two occupants](../../construction/21-equipage.md): build bodies and clothing, display according to masses and correct junctions.
- [22. Check in FlightGear](../../construction/22-verifications-visuelles.md): prepare an isolated session, inspect surfaces and film an honest presentation.
- [23. Survey the forward shape](../../construction/23-releves-avant.md): photo reference points, uncertainty, fixed/moving inventory and native comparison before rebuilding.
- [24. Rebuild forward curves](../../construction/24-formes-avant.md): nose, shell, glazing, smoothing and native comparisons, with each part illustrated.
- [25. Finish shapes and frames](../../construction/25-finitions-avant.md): photo/model comparison, upper nose, rear junction, seals, fasteners and mast junction; native tests and limits.
- [26. Open the canopy](../../construction/26-ouverture-verriere.md): ground control, handle, fixed rear glazing and FlightGear evidence.
- [27. Observe junctions and the rear seat](../../construction/27-raccords-arriere.md): fitted glazing, grey panels, shaped backrest and strap opening.
- [28. Compare the canopy silhouette](../../construction/28-silhouette-verriere.md): ongoing correction, profile, opening and rear seat.
- [29. Check dimensions and the upper rear fuselage](../../construction/29-dimensions-et-fuselage.md): manual dimensions, corrections and native comparison.
- [30. Place wheels using manual reference points](../../construction/30-reperes-et-train.md): stations, distances, height and attitude limits.
- [31. Bring the drawing into contact with the ground](../../construction/31-contacts-sol.md): contacts, resting attitude, rolling and suspension limits.
- [32. Keep the tyre above ground](../../construction/32-pneu-au-sol.md): compression, inclination and native close-ups.
- [33. Make the tyre follow a slope](../../construction/33-pneu-pentes.md): ground probes, inclined bench and limits.
- [34. Observe the tyre moving on a slope](34-roulage-pentes.md): frame-by-frame measurements and test-session cleanup.
- [35. Recognize wheels beneath the wings](35-roues-aile.md): springs, native views and aligned contacts, with rigid-tyre limitations.

## Rules for future workshops

New workshops follow the [accessible writing guide](../guide-redaction.md).
Each task states its goal, actions, images and expected result.

- [36. Compare the profile with manual drawing A12](36-comparaison-a12.md): overlay, pilot references and alignment limits.

- [37. Correct the nose and skid](37-nez-patin.md): curved shoe, contacts and measurement limitations.

- [38. Join the wing to the rear fuselage](38-profil-arriere.md) : A12 profile and estimated-angle limitations.

- [39. Revise the nose and canopy](39-nez-verriere.md).

- [40. Refine the annotated areas](40-retouches-profil.md).

- [41. Separate the rudder](41-gouvernail.md).

- [42. Compare top and front views](42-vues-a1.md).

- [43. Round the horizontal tail](43-empennage-arrondi.md).

- [44. Check dive brakes against J1](44-aerofreins.md).

- [45. Open the four dive brakes](45-quatre-aerofreins.md).

- [46. Restore the dimensioned wing outline](46-contour-ailes.md).

- [47 — Measure wing angles](47-angles-ailes.md)

- [48 — Add wing twist](48-vrillage.md)

- [49 — Keep elevator surfaces blue](49-profondeur-bleue.md)

- [50 — Measure A1 landmarks](50-reperes-contours.md)
- [51 — Reposition the horizontal tail](51-position-empennage.md)

- [52 — Refine the nose and connect the canopy](52-largeur-nez.md)

- [53 — Clear the dive brakes](53-peau-aerofreins.md)

- [54 — Measure the ailerons before splitting the wing](54-releves-ailerons.md)

- [55 — Build the moving ailerons](55-ailerons-mobiles.md)

[56 — Canopy survey and five positions](56-releves-verriere.md).

- [57 — Locate frame contacts](57-contacts-verriere.md)
- [58 — Clear the moving frame](58-degagement-cadre.md)

- [59 — Slope the front canopy rim](59-bord-avant-verriere.md)

- [60 — Survey the rear door](60-releves-porte.md)

- [61 — Correct the door outline](61-contour-porte.md)

- [62 — Separate the door skin](62-peau-porte.md)

- [63 — Open the rear door on the ground](63-ouverture-porte.md)

- [64 — Locate the backrest and rear occupant](64-dossier-passager.md)

- [65 — Identify the panel behind the head](65-protection-tete.md)

- [66 — Correct half-moon faces](66-faces-demi-lune.md)

- [67 — Inspect the grey panel under different lighting](67-eclairage-panneau.md)

- [68 — Round the moulding behind the head](68-moulage-panneau.md)

- [69 — Check opening after the moulding change](69-ouverture-alpha26.md)

- [70 — Reframe the cockpit](70-cadrage-cockpit.md)

- [71 — Check the grey panel outline](71-contour-panneau.md)

- [72 — Make worn harnesses visible](72-harnais-portes.md)

- [73 — Identify both release controls](73-commandes-largage.md)

- [74 — Check the functional release](74-largage-fonctionnel.md)

- [75 — Check the native cable](75-cable-natif.md)

- [76 — Check the nose connection](76-alignement-cable.md)

- [77 — Connect the cable to the hook](77-crochet-nez.md)

- [78 — Check release limitations](78-limites-largage.md)

- [79 — Reject empty captures](79-captures-valides.md)

- [80 — Protect legacy capture tools](80-captures-anciennes.md)

- [81 — Check the other 22 tools in FlightGear](81-outils-natifs.md)

- [82 — Frame the rear seat and spoilers](82-cadrages-demo.md)

- [83 — Diagnose 1 × 1 pixel captures](83-diagnostic-captures.md)

- [84 — Prevent minimized-window captures](84-fenetre-capture.md)

- [85 — Check every legacy capture](85-captures-repetees.md)

- [86 — Check the other per-capture scenarios](86-scenarios-par-capture.md)

- [87 — Protect a capture without the launcher](87-captures-autonomes.md)

- [88 — Check the 30 standalone commands](88-matrice-autonome.md)

- [89 — Frame both wing-tip wheels](89-cadrage-roues-aile.md)
