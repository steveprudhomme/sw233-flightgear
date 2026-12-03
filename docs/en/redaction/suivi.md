# Track the documentation review

[Français](../../redaction/suivi.md) · English

**Audience:** project reviewers. **Goal:** identify what has been reviewed and what still needs testing.
**Before starting:** read the [writing guide](../guide-redaction.md) and identify the batch files.

## Understand the states

The scope includes all documentation, including text shown in FlightGear and tools.
The [file inventory](../../i18n/inventaire.json) identifies files that can contain text.
It does not prove that each sentence or image has been examined.

| State | What it establishes | What it does not establish |
|---|---|---|
| To review | The file has been identified | Its content has not yet been assessed |
| Reviewed | The passage was compared with project rules | The user has not yet tried the task |
| Automatically checked | The named check passed | Readability, meaning and complete accessibility still need examination |
| Tried in the interface | The named workflow was performed under the stated conditions | Other devices and situations are not covered |
| Tried by a beginner | Someone from the intended audience followed the task | One person does not represent all readers |

These states describe independent checks. Do not replace a missing state with a result from another column.
Legal notices and original references retain their text. Review their explanations in project guides.

## Review by content family

| Family | Files or entry points | Next check |
|---|---|---|
| Overview and installation | [README](../../../README.en.md), [installation](../../../INSTALL.en.md) and French versions | Four Diátaxis entry points, symptom-based troubleshooting and FR/EN workflows |
| Manual and tutorial | [Contents](../construction/README.md), workshops, guides and references | Audience, prerequisites, terms, steps, results, evidence and images |
| Project rules | [Contribution](../../../CONTRIBUTING.en.md), [writing](../guide-redaction.md), versioning and conduct | Complete scope and consistent terminology |
| Release notes | [History](../../../CHANGELOG.md) and release descriptions | Resolved problem, visible effect, version, checks and limitations |
| GitHub forms | [Bug](../../../.github/ISSUE_TEMPLATE/bug_report.md), [proposal](../../../.github/ISSUE_TEMPLATE/feature_request.md), [change](../../../.github/PULL_REQUEST_TEMPLATE.md) | Simple, equivalent questions in both languages |
| Help and errors | Dialogues, checklists, Nasal scripts and Python tools in the inventory | Actual labels, a clear problem and corrective action |
| Images and videos | Tutorial illustrations and linked evidence | Alternative text, captions, embedded text, subtitles and text equivalents |

A page can contain several content types. Separate procedure, reference and explanation when that helps the reader.
Images require visual examination: a text-file inventory cannot find all their annotations.

## Repeat the available checks

From the project root, run:

```powershell
python -m tools.translations
python tools/check.py
```

The first check compares tracked translations, copyable blocks and local link targets.
The second checks technical source rules.
These commands do not check the STE dictionary, external sites, contrast or comprehension.

If a check fails, correct the affected text and its translation.
Do not change a fingerprint only to remove an error.

## Record each trial

For each trial, record the following information:

| Information | Example of data to record |
|---|---|
| Page and version | File path and commit used |
| Date and context | Date, browser or FlightGear, window size |
| Task | Exact action requested of the reader |
| Checks | Links, keyboard, contrast, zoom, narrow screen or comprehension |
| Result | Successful action, observed difficulty or check not performed |
| Correction | Change made and trial to repeat |

On a published page, check its language, heading order and keyboard navigation.
Also check contrast and narrow-screen reading without information loss.
Then ask a beginner to follow an activity and explain the result in their own words.
Do not assess their school level: improve the document.

## DOC-60 status

On 3 December 2026, the French and English guide was extended to all documentation.
The inventory was updated to prepare reviews, without declaring older files validated.
The GNU Rebuild The Sky guide is a writing reference; its checks are not SW233 results.

The complete WCAG audit, complete STE check and ISO assessment remain open.
Beginner trials and published-page testing of this revision remain pending.
Later batches will record their files and results in the [roadmap](../../../ROADMAP.md).

### DOC-60.3 — Entry points and forms

Both READMEs and manual entry points were reviewed around the four needs and symptom-based troubleshooting.
The three GitHub form templates now present questions in French and English.
The README preparation steps give one action per step.
Commands remain identical between languages.

Local targets, used heading anchors and translation tracking were checked.
GitHub form rendering and keyboard use still require an interface trial.
