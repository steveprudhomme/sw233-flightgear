# Roadmap review — 1 January 2027

[Français](../../planification/revue-roadmap-2027-01-01.md) · [Roadmap](../../../ROADMAP.md)

**Audience:** maintainer and project followers.
**Goal:** understand completed work and select the next stage.

## Method and project guide

The DOC-82 plan was committed as `58b6131` before the review.
The review matches checkboxes to workshops, saved reports and GitHub releases.
It does not rerun FlightGear: no model geometry or control changes.

The project guide was read on Google Drive, using its French edition dated 30 December 2026.
Its repository, testing and publication sections guide this review.
Each next stage states its owner, goal, deliverable and checkable result.
French and English change together. Historical evidence remains available.

The guide's LaTeX examples concern a form. They do not restore LaTeX to the SW233 manual.
The manual retains DITA 1.3 and its four formats.
This review is not a full compliance audit against the guide or accessibility standards.

## Checkboxes matched to evidence

| Item | Decision | Evidence and limit |
|---|---|---|
| VIS-05k.2, cushions | Checked | Workshop 71, VIS-79C.6/.7: separate volumes and clearances. Estimated dimensions. |
| VIS-79B.1, contacts | Split into completed and remaining work | Workshops 57/58: 137 poses checked. Coplanar tangencies and continuous motion remain open. |
| VIS-81, documentation and test | Two boxes checked | Workshops 73/74 and alpha.31/.32: control identified, built and tested. Estimated travel. |
| VIS-81.4, connection correction | Checked | Workshop 77 and stage116 report: simplified hook, force point and cable aligned. |
| VIS-81.5, publication | Checked | PR #40 merged; alpha.33 published. Four successful checks and two distributed files. |
| VIS-79C, moulding | Completed status retained | Maintainer visual acceptance already recorded. Actual width and depth remain open. |
| DOC-70, DITA pipeline | Completed status retained | Existing publication guide and verification file. This does not mean all workshops are converted. |

Evidence links: [cushions and panel](../construction/71-contour-panneau.md),
[contacts](../construction/58-degagement-cadre.md),
[release control](../construction/74-largage-fonctionnel.md),
[hook](../construction/77-crochet-nez.md),
[native report](../../images/lot116/report.json),
[DITA publication](../../dita/publishing/README.en.md).

## Why some checkboxes remain open

| Group | Work already present | What prevents full closure |
|---|---|---|
| VIS-05 and VIS-58 | Several published silhouette corrections | Parent criteria also cover missing references, details and acceptance. |
| VIS-05k.1, VIS-50 | Moulded panel and strap opening | Placard and opening identification; exact dimensions not established. |
| VIS-05g.2, EXT-47e | Working control and simplified hook | Actual travel, hook variant, detailed mechanism and ring unconfirmed. |
| VIS-05k.3, VIS-80.2 | Worn harnesses with volume | Hidden returns, anchors and resting harnesses. |
| C44, VIS-49 | Animated canopy and door | Real mechanism, travel, full reset and some physical interactions. |
| VIS-66 and DIM | Side, top and front overlays | Missing manufacturer underside drawing; total-height conditions to confirm. |
| EXT-47 and livery | Several accessories and provisional livery | Dimensions, views of both sides, step, antenna and exact aircraft identity. |
| I18N-01, CODE-01, DOC-60/61 | Batch reviews and translations | Full coverage, beginner trials and accessibility not demonstrated. |
| PED-01 | Video project recorded | Official syllabus, rights, pilot script and qualified review to prepare. |

Old “publication pending” statements are historical findings.
The current summary and later publication reports give the current status.
No overall percentage is calculated: checkboxes vary in scope and some goals overlap.

## Recommended next steps

1. Complete VIS-81.6: hook references, physical key and native towing scenarios.
2. Continue visual corrections using the manual and photographs, with useful overlays.
3. Identify equipment below the wing and complete documented accessories.
4. Expand translations and the manual; have a beginner try a workflow.
5. Then prepare a pilot video lesson from the confirmed practical syllabus.

Bilingual documentation accompanies each model stage. The full documentation review remains the second priority.

## Reference

Prud’Homme, S. (2026). *Démarrer un projet libre : guide de terrain, édition française* [Project guide].
[Google Drive copy supplied by the maintainer](https://drive.google.com/file/d/1MkNXckDvJDO6fqqxecxh1-5_Dmq4iaxM/view).
Accessed 1 January 2027. Document access may require permission.
The guide is cited; its private copy is not redistributed in the repository.
