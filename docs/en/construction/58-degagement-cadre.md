# 58 — Clear the moving frame from the wing root

[Français](../../construction/58-degagement-cadre.md)

**Goal:** remove the contact found in [workshop 57](57-contacts-verriere.md).
This page is for contributors who compare geometry and rendering.
The prior plan is `854c1b8`. This correction prepares **0.1.0-alpha.19**.

## Move the three affected parts

The moving rear frame shifts forward by up to 20 mm. The seal and screws follow this displacement.
Displacement starts gradually at x = 1.60 m and reaches 20 mm at x = 1.84 m.
These coordinates use the construction frame, where x increases toward the tail.
This value is a model adjustment, not a manufacturer dimension.
Glazing, wings and pivot remain unchanged. Source comparison confirms that only three groups changed.
The recipe is in `tools/airframe_geometry.py`, function `build_enclosure`, then `inset_trim`.
The same code appears in the [shell construction workshop](../../construction/24-formes-avant.md).

## Compare with the manual

E15 shows the frame and its slope. E16 identifies its parts; neither page gives external canopy dimensions.
The overlay retains the two anchors, rotation and uniform scale from workshop 56.
Brown shows the moving frame. Blue shows the glazing.

![E15 drawing and model overlay: the brown frame remains sloped; silhouette differences remain at the crown and front.](../../images/lot82/survey/e15-canopy-en.png)

Crown and front-frame differences remain pending. This stage corrects contact; it does not declare the silhouette complete.
The A12 overlay remains identical for the shell and glass because these parts do not change.

![A12 overlay of nose, glazing and skid: their outlines are retained in this stage.](../../images/lot82/profile/a12-canopy.png)

## Check the result

Requirements: Python and installed development dependencies. Use the repository root.

1. Run the contact check.

```powershell
python -m tools.canopy_contact build/canopy-contacts.json --faces
```

2. Check that all 137 positions contain no items in `hits` or `proper_face_crossings`.
3. Rebuild the workbook in a new folder.

```powershell
python -m tools.check_workbook build/canopy-workbook
```

The [alpha.19 report](../../images/lot82/alpha19-contacts.json) detects no interior vertex or proper face crossing.
The automated test now checks all 137 positions on the exported mesh.
Coplanar surfaces and motion between two positions remain uncertified.

## Look in FlightGear

The complete package was checked in FlightGear 2024.1.7: 50 captures and 14 native assertions.
Views cover 0, 25, 50, 75 and 100%, with and without occupants.
Additional close-ups cover 0, 5, 12, 25 and 100%, from both sides.
The closed junction shows no visible gap in these views. Occupants appear in the intended captures.

![FlightGear close-up with closed canopy and two occupants: the frame-to-wing junction is visible.](../../images/lot82/native/close-140-crew-1-000.jpg)

![FlightGear close-up at full opening: the frame clears the area beside both occupants.](../../images/lot82/native/close-220-crew-1-100.jpg)

Positions are imposed with the flight model disabled. These are neither duration measurements nor flight tests.
The [general-view report](../../images/lot82/native/canopy-report.json) and [close-up report](../../images/lot82/native/close-report.json) retain hashes.
Initial captures were rejected: a minimized window, then missing resources in unassembled sources.
Only the complete package produces the images published here. FlightGear sessions are closed after each test.
The rear door, backrest and final silhouette acceptance remain open in the ROADMAP.
