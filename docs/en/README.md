# SW233 manual: choose your path

[Français](../README.md) · English

**Audience:** people who use, discover or improve the model.
**Goal:** find the right page for your need.
**Before starting:** to try the glider, have FlightGear available and follow the installation guide.

This manual accompanies a prototype under development. The [working version](../../VERSION) can differ from published packages.
Translation is ongoing: consult the [language tracker](../i18n/README.md).

## Learn with a tutorial

A tutorial guides you through a first successful activity.
Open the [beginner workshop (French)](../atelier.md) to discover the project, then the [illustrated contents](construction/README.md).

For a comparison activity in English, follow [workshop 36: compare the profile with the manual](construction/36-comparaison-a12.md).
You will produce an image that overlays the two profiles without stretching the drawing.
This image helps identify differences; it does not validate all dimensions.

## Complete a specific task

A how-to guide helps you achieve a result when you already know the basics.

| Task | Procedure |
|---|---|
| Install the model | [Prepare and launch a package](../../INSTALL.en.md) |
| Propose a correction | [Contribute to the project](../../CONTRIBUTING.en.md) |
| Check a translation | [Track a translation](../i18n/README.md#suivre-une-traduction--track-a-translation) |
| Prepare a release | [Apply SemVer versioning](../../VERSIONING.en.md) |

## Look up a reference

A reference gives precise information, including units and limitations.

| Information needed | Reference |
|---|---|
| Name of a landing-gear part | [French and English glossary](../i18n/glossaire.md) |
| Dimensions and reference points used | [Maintenance-manual stations (French)](../references/manuel-stations-369.md) |
| Origin of a parameter | [Model sources (French)](../sources.md) |
| Writing rules | [English guide](guide-redaction.md) |
| Remaining work | [Roadmap (French, recent tasks bilingual)](../../ROADMAP.md) |
| Changes already recorded | [History (French, recent entries bilingual)](../../CHANGELOG.md) |

A station is a distance from a shared reference point. Do not confuse it with a coordinate measured from another origin.
Values in a manual example do not automatically describe every aircraft.

## Understand how it works

An explanation presents the reasons for a choice and the relationships between project components.
Read the [architecture](architecture.md) to distinguish visible geometry, flight calculations and controls.
Read the [validation methods (French)](../validation.md) to understand what tests can establish.
The [writing review tracker](redaction/suivi.md) separates editorial review, automatic checks and reader trials.

## Solve a problem

Start with the symptom you observe. Troubleshooting explains what to check and correct.

| Symptom | Where to look |
|---|---|
| Python or Pillow is missing | [Installation troubleshooting](../../INSTALL.en.md#troubleshooting) |
| The output folder already exists | [Build a new package](../../INSTALL.en.md#build-a-new-package) |
| The program or terrain is missing | [Check paths](../../INSTALL.en.md#check-paths-without-starting) |
| An older version appears | [Installation troubleshooting](../../INSTALL.en.md#troubleshooting) |
| A tracked translation is reported stale | [Check the translation](../i18n/README.md#suivre-une-traduction--track-a-translation) |

If the problem persists, [report a problem](https://github.com/steveprudhomme/sw233-flightgear/issues/new?template=bug_report.md).
Include the version, steps followed and observed result.

## Follow DITA conversion

The [initial DITA 1.3 topics](../dita/README.en.md) provide French and English maps and topics.
DITA is an XML source format; this first batch does not replace Markdown guides.
Complete conversion and HTML or PDF publication remain pending.

## Check this path

Local targets and commands in translations are automatically checked.
Beginner trials and a published-page audit remain pending.
The structure follows [Diátaxis](https://diataxis.fr/start-here/); it is not an ISO certification.
