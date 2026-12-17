# 64 — Locate the backrest and rear occupant

[Français](../../construction/64-dossier-passager.md) · [Contents](README.md)

**Audience:** model reviewers. **Goal:** compare the backrest, occupant and strut in one coordinate frame.
**Preparation:** use the alpha.23 package, Python, Pillow and the local maintenance manual.

The strut is the bar that supports the wing. The datum is the origin used to measure loading arms.
A loading arm locates a mass in the balance calculation. It does not give the backrest position.

## Read the evidence

| Source | Retained information | Limit |
|---|---|---|
| A12, PDF 20 | Front arm 43.80 in; rear arm 74.70 in; wing leading edge 66.34 in | Example aircraft 369; no eye position |
| B15–B16, PDF 38–39 | Rear backrest 22D328-5; rear cushions 33320D-1 and 33320D-3 | No usable mounting dimensions on these pages |
| B24, PDF 47 | Backrest liner 33330-1, then 33330-3 from serial number 200 | The drawing does not measure the moulding seen in photographs |
| Annotated strut photograph | The maintainer requests backrest alignment with the strut | Perspective view; no exact dimension |

See the [manual identification](../../references/manuel-stations-369.md) and [photograph register](../../references/corrections-lot46.md), currently in French.
Part references do not prove their exact installation in the photographed aircraft.

## Repeat the comparison

1. Extract the alpha.23 package into a working directory.
2. Prepare the A12 scan at 1082 × 1400 pixels, with the same margins as the previous comparison.
3. Run the command from the repository root, with the three paths adapted to your computer.

```powershell
python -m tools.rear_cabin_survey --aircraft D:/SW233-work/release-87/package/Aircraft/SW233 --scan D:/SW233-work/vis88/a12-020.png --output docs/images/lot88
```

4. Open the side and top images.
5. Read `survey.json` for measurements and file hashes.

**Expected result:** four FR/EN images and a JSON report. The model and manual sources remain unchanged.
The check uses both wheel centres, as in previous comparisons.
A single scale preserves proportions; the scan is not stretched in one direction.

![A12 overlay: the purple backrest lies within the grey strut region; the red rear occupant is below the wing junction.](../../images/lot88/a12-cabin-en.png)

The black drawing comes from the manual. Coloured outlines come from the exported mesh, without perspective.
Anchor selection has a four-pixel allowance, approximately 36 mm in this alignment.
This allowance is not a manufacturer measurement accuracy.

![Isolated top view: occupants are centred, seats are brown and the rear backrest is purple.](../../images/lot88/cabin-top-en.png)

Wings and skin are hidden in this analytical view. The side-view legend describes the colours.

## Understand the measurements

The x axis runs from nose to tail. All values below belong to the alpha.23 model.

| Item | Longitudinal x bounds |
|---|---|
| Moulded backrest | 2.420 to 2.486 m |
| Struts | 2.322 to 2.530 m |
| Rear occupant head | 2.148 to 2.348 m |
| Rear occupant body | 1.601 to 2.395 m, including feet |

The backrest remains within the longitudinal strut extent. This meets the requested side-view landmark without proving each attachment.
The backrest starts 25 mm behind the body's aft limit and 72 mm behind the head's aft limit.
These values are minimum separations along x. They measure neither cushion support nor comfort.
The backrest and these two groups therefore cannot intersect in this fixed pose.
Other contacts, straps and different human sizes need separate checks.

Relative to the wing leading edge, A12 places the front mass 0.572516 m forward and the rear mass 0.212344 m aft.
These distances use station differences, converted at 0.0254 m per inch.
The flight file still contains 43 and 85 in. Its origin must be related to the datum before correction.
This stage retains these values: moving a mass from a silhouette could change flight behaviour without sufficient evidence.

## Check in FlightGear

The session uses the published package and a stopped flight model, with test properties to open the door.
It checks rendering, not a real flight condition. The door is fully open; the front canopy remains closed.
Views show the cabin with and without occupants. Each session is closed after capture.

![FlightGear side view: the rear occupant sits below the wing and ahead of the backrest, with the door open.](../../images/lot88/native/cabin-90--8-crew-1.jpg)

The side view confirms the general relationship. The strut and wing hide part of the backrest.
Capture reports record the camera, occupants and door position read back from FlightGear.

![FlightGear view from above: both occupants and cushions are visible between the wings.](../../images/lot88/native/cabin-90-70-crew-1.jpg)

Ten native captures were produced in two sessions; both sessions were closed.
The low view hides the cabin; it does not establish interior support.

## Result and next work

This evidence does not establish a required longitudinal backrest move.
The moulded shape, cushions and support points still need refinement against close photographs.
The model retains **0.1.0-alpha.23**: this stage adds a diagnosis without geometry or behaviour changes.
Loading-arm review remains a separate task, with origin checks and balance tests.
Overall silhouette acceptance by the maintainer remains open.
