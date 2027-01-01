# 77 — Connect the cable to the hook

[Français](../../construction/77-crochet-nez.md) · [Previous diagnosis](76-alignement-cable.md)

**Audience:** people who check the model. **Version:** 0.1.0-alpha.33.
The VIS-81.5 plan was committed as `4e34f47` before construction.

## Geometry and limits

Maintenance manual assembly D44 distinguishes the main hitch from the optional CG hitch.
We add a simplified main hook and a support that enters the shell.
The handling tube remains separate. The optional CG hitch remains absent.
D46 variants depend on serial number; this shape does not reproduce a certified variant.

All dimensions below are **estimates** in the model frame: x aft, y right, z up, in metres.

| Component | Value |
|---|---|
| Hook curve centre | x 0.570; y 0; z −0.425 |
| Curve radius | 35 mm |
| Section radius | 10 mm |
| Support | x 0.605; z −0.425 to −0.385; radius 18 mm |
| Cable attachment | x 0.535; y 0; z −0.425 |

The hook forms a semicircle with capped ends. Its opening remains visible after release.
The part is static: its arm, spring and the real cable ring are not yet simulated.
The winch and aerotow force points use the same estimated attachment.
This move also changes their lever arm in the simulation; launch performance remains unvalidated.

## Check the result

![FlightGear close view: the white cable now reaches the hook end below the nose.](../../images/lot116/rear-attached.jpg)

Figure 1 — Native cable connected to the hook before release.

![Same view after release: the hook remains attached below the shell and the cable is gone.](../../images/lot116/rear-released.jpg)

Figure 2 — After rear release. The separate handling tube remains visible above.

FlightGear 2024.1.7 calculated 60.53 lb before rear release and 60.51 lb before front release.
Each control reduced tension to zero; it remained zero one second later.
Ground contact remained true. The session was closed.
The [native report](../../images/lot116/report.json) contains coordinates and digests for all four captures.
The airborne aerotow cable attachment and detailed mechanism still need checks.

## Reproduce

1. Rebuild the package with the updated tutorial recipes.
2. Run the [close cable test](76-alignement-cable.md) with this new package.
3. Compare the attachment before and after release in the resulting images.

The geometry and flight recipes define the part and force point together.
Do not move only the cable drawing to hide an incorrect force point.
