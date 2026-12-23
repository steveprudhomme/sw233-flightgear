# 70 — Reframe the cockpit

[Français](../../construction/70-cadrage-cockpit.md)

**Audience:** model reviewers. **Goal:** see contacts during opening.

The planning commit precedes testing. The model remains unchanged at alpha.26.
Thirty new images cover three directions, five positions and two occupant states.
All 14 native assertions pass. FlightGear was closed after the session.
Positions are imposed with a null flight model: this does not measure animation duration.

![Frame halfway open in front of the rear occupant.](../../images/lot94/arriere-1-050.jpg)

The rear view shows the frame clear of occupants at the five inspected positions.
The geometric wing check covers 137 positions. No interior vertex or face crossing is detected.
This check excludes the nose, instruments and occupants. It does not certify continuous motion.

![Closed side view: a shape hides the junction near the camera.](../../images/lot94/charniere-1-000.jpg)

This obstruction prevents a conclusion about the closed junction. Move the camera outside nearby volumes.
A second session adds 30 images with the camera shifted by 0.35 m and raised by 0.50 m.
The closed junction is visible again. The frame leaves the nose and stays above the panel in inspected poses.
No visible occupant penetration was found. Both sessions are closed.
VIS-79D is closed for the five-pose visual check and control assertions.
Hidden areas and continuous motion are not certified. A menu appears in some forward views.

![Clear view of the closed junction.](../../images/lot94/clearance/charniere-1-000.jpg)
![Frame clear of the instrument panel at 75%.](../../images/lot94/clearance/nez-0-075.jpg)

[Shifted camera report](../../images/lot94/clearance/report.json)
Real dimensions and mechanical travel still require confirmation against the manual and photographs.

[Recorded cameras and positions](../../images/lot94/report.json) · [Wing check](../../images/lot94/contacts.json)

## Final check without menus

Ten additional images show the nose and panel without menus, at five positions, with and without occupants.
The frame clears the nose; no visible panel penetration was found in these poses.
All 14 native assertions pass again. The FlightGear session is closed.

![Canopy halfway open, with the panel visible without menus.](../../images/lot95/nez-1-050.jpg)

[Final report](../../images/lot95/report.json). The check covers observed poses only, without continuous-motion certification.

## Verify publication

VIS-79E.1: the workbook was rebuilt in a new directory, with no difference from repository sources.
Source checks and all 53 translation pairs pass. Both indexes link to workshops 69 and 70.
No aircraft file changes; the published version remains alpha.26.
Visual acceptance of the moulding and its real depth remain open under VIS-79C.
