# 78 — Check release limitations

[Français](../../construction/78-limites-largage.md) · [Built hook](77-crochet-nez.md) · [Contents](README.md)

**Audience:** people who check the model. **Tested version:** 0.1.0-alpha.33.
**Result:** both controls remove native ground tension for the winch and aerotow cable.
The VIS-81.6 plan was committed as `cc7eb32` before work started.
The model is unchanged. This stage adds a test tool and evidence.

## What the manual confirms

The supplied *Schweizer 2-33 & 2-33A Parts and Maintenance* manual distinguishes two main installations.
Pages D44–D48 correspond to PDF pages 127–131; the reviewed sheets show revision “12/1/81”.

| Serial numbers | Main installation, D44 | Hook, item 44, D46 | Arm, item 45, D46/D47 |
|---|---|---|---|
| 1–538 and 542–568 | 22206-1 | 1B221-3, large | 1B217-1 |
| 539–541 and 569 onwards | 33926-1 | 10232A-1, small | 1B217-5 |

D45 lists two R-16 knobs. D44 also distinguishes the optional centre-of-gravity hook, absent from the model.
D46 specifies the internal cable as “3/32 × 7 × 7”. This designation does not dimension the external tow cable.
D48 completes the optional installation's fastener and stop list.
These pages do not give the exterior dimensions needed to certify our simplified hook.

The represented aircraft's serial number remains unconfirmed. Number 369 belongs to the manual's weight-and-balance example.
It cannot select the variant for our provisional C-FYLP livery.
The 35 mm radius, 10 mm section radius and support remain estimates from [workshop 77](77-crochet-nez.md).
The visual 25 mm handle travel is also estimated.

The checked local PDF has this SHA-256 digest:
`74161efcfebc3b5d744f3e0503677f157382a51141d3d7c63096ac6d18835b14`.
Its pages remain local; the images below show our model in FlightGear.

## Two different tests

The **winch** pulls the cable from the ground. The test uses FlightGear's native winch.
The control is activated when calculated force exceeds 10 pounds-force.
The glider does not take off during the samples.

For the **aerotow cable**, an artificial target represents a tow aircraft's attachment point.
It is created in `ai/models`, 50 metres ahead of the glider, then moved to 60 metres.
The cable is 60 metres long. The hook offset produces slight extension.
FlightGear calculates the tension; the tool does not write any force into JSBSim.
The target has no visible aircraft or flight model. This test does not represent a tow flight.

The tests use FlightGear 2024.1.7, JSBSim, CYJN and the alpha.33 package.
Both programs close their own session, even when a check fails.

| Test | Force before release | Force after release and after 1 second |
|---|---:|---:|
| Winch, rear handle | 60.48 lbf | 0 lbf |
| Winch, front handle | 59.72 lbf | 0 lbf |
| Aerotow target, rear handle | 16.68 lbf | 0 lbf |
| Aerotow target, front handle | 16.68 lbf | 0 lbf |
| Aerotow target, o-key script | 16.68 lbf | 0 lbf |

The key binding is read from FlightGear, then its script is executed.
This checks the configured script, not receipt of a physical key or a synthetic keyboard event.
**A human press of o remains to be checked.**

## Examine the connection

![White aerotow cable connected to the hook below the nose in FlightGear; the artificial target is outside the frame.](../../images/lot117/aerotow/rear-attached.jpg)

Figure 1 — Attached aerotow cable. The handling tube is a separate part above it.

![Same view after rear release: the aerotow cable has disappeared and the static hook remains visible.](../../images/lot117/aerotow/rear-released.jpg)

Figure 2 — After release. The simplified hook does not yet have a moving arm.

![Winch cable attached to the same hook below the nose before release.](../../images/lot117/winch/rear-attached.jpg)

Figure 3 — Separate winch test with the same close view.

The force point is **0.535 / 0 / −0.425 m** in the construction frame.
The native connection is **−0.535 / 0 / −0.425 m**: its x axis is reversed.
The tool checks this conversion with a 0.01 mm tolerance; this is not manufacturer precision.
The images confirm connection to the visible hook. They do not measure the real aircraft.

[Aerotow report](../../images/lot117/aerotow/report.json) · [Winch report](../../images/lot117/winch/report.json).
Each report contains values, image digests and session closure confirmation.

## Repeat the tests

Prerequisites: Python, project dependencies, FlightGear, data, scenery and the installed alpha.33 package.
Use new output directories and two free local ports.

1. Open a terminal at the repository root.
2. Replace the `PATH` values with local paths.
3. Run the winch test.

```powershell
python -m tools.cable_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-winch" --nose-view
```

4. Run the aerotow cable test.

```powershell
python -m tools.aerotow_bench --fgfs "PATH/fgfs.exe" --fg-root "PATH/fgdata" --aircraft "PATH/Aircraft" --scenery "PATH/TerraSync" --output "PATH/new-aerotow"
```

5. Open each `report.json` file in the requested directory.
6. Check for `passed: true` and `session_closed: true`.
7. Compare images before and after release.

Forces can vary slightly between runs. The criterion is positive tension, then zero tension after release.
**No tension:** read `flightgear.log`; check the target and native module compatibility.
**Directory rejected:** select a new directory. The tool does not replace existing evidence.

## What remains open

- Serial number, real variant, dimensions and mechanism details.
- A human press of the o key.
- Full winch launch, takeoff, tow flight and tow-aircraft behaviour.
- Support for cable parameters from real data.

The new evidence does not close these limitations. Previously published PDFs do not include this workshop.

## Stage checks

All 181 tests, Ruff, 62 translation pairs and workbook reconstruction pass.
The 60 rebuilt aircraft files match the tested package, apart from line endings.
The [validation record](../../images/lot117/validation.json) records these results and unperformed checks.

## Integration and evidence correction

[PR #41](https://github.com/steveprudhomme/sw233-flightgear/pull/41) was merged after four successful checks, at `cc9655b`.
The second run's six aerotow captures were 1 × 1 pixel and provided no visual evidence.
They are replaced with the first run's 1280 × 720 images, matching report and image digests.
Rounded table results are unchanged. The automatic coordinate check was added for the second run.
The first report's coordinates also support this conversion check; they do not certify actual dimensions.
Automatic empty-capture rejection remains to be added before the next test.
