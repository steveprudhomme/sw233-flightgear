# Write documentation that is easy to use

[Français](../guide-redaction.md) · English

**Audience:** documentation contributors. **Goal:** prepare clear instructions and record their checks.
**Before starting:** know the task you will explain and locate its source files and evidence.

Since 3 December 2026, apply this guide to all project documentation.
This includes manuals, READMEs, guides, release notes, rules, GitHub forms, error messages and in-application help.
Older pages remain in scope: review them progressively using the [tracking inventory](redaction/suivi.md).
Keep the original text of licences and reference documents. Explain their role in project guides.

Aim for **WCAG 2.2 level AA**, plus **AAA criterion 3.1.5** for reading support.
This target does not mean that the project meets all AAA criteria.
The original rules from 17 November 2026 remain applicable.
The tutorial is intended for a 10-year-old discovering the project.
Other documents identify their audience and required knowledge.
This English adaptation retains the French guide’s purpose. Language-specific rules are identified below.

## Choose references

| Reference | Project use | Limit |
|---|---|---|
| [WCAG 2.2 in French](https://www.w3.org/Translations/WCAG22-fr-20260922/) | Aim for level AA for content and its interfaces | Check the published page, not only Markdown |
| [Understanding criterion 3.1.5](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) | Supply a simple explanation of complex text | This AAA criterion uses lower-secondary reading ability, not age 10 |
| [CAN-ASC-3.1:2025](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Organize writing and testing with readers | A completed checklist alone does not prove compliance |
| [French in Quebec elementary schools](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/primaire/francais-langue-enseignement) | Choose explanations suited to elementary learning | Age does not guarantee the same reading ability |
| [French in Quebec secondary schools](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/secondaire/francais-langue-enseignement) | Prepare additional technical explanations | Do not require this level for the beginner pathway |
| [Simple French](https://github.com/quantumsheep/simple-french) | Keep vocabulary consistent and simplify technical instructions | Independent MIT-licensed project, not the official GIFAS guide |
| [ASD-STE100, Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf) | Guide technical English writing | Vocabulary and rules need a dedicated check; short sentences do not prove compliance |
| [Diátaxis](https://diataxis.fr/start-here/) | Organize four needs: learn, act, look up and understand | An organization method, not a certification |
| [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) | Guide the structure and content of information for users | Full text not verified; no formal compliance claim |
| [GNU Rebuild The Sky — writing](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md) | Extend scope, translation and organization rules | Adapt examples to SW233; do not present that project’s test results as our own |

Consult Quebec programs, learning progressions and evaluation frameworks.
The [resource inventory](../references/ressources-redaction.md) lists the 14 links and their fingerprints.
The French source records updated programs for familiarization in 2026–2027 and mandatory implementation from the 2027–2028 school year.
Identify the edition used; do not mix it with earlier programs.
These French-language education references inform the French pathway. They are not an English reading-level certification.

The GNU guide was consulted on 3 December 2026: Git file fingerprint `94aaf6b222680e3a252a071ea707773234305df2`.
ASD-STE100 Issue 9 is dated 15 January 2025. Use the publisher’s copy without redistributing it here.
Reading the ISO catalogue entry does not replace examining the full text.

## Organize around the reader’s need

Provide the four Diátaxis entry points in both languages.
Add a direct troubleshooting entry, organized by symptom.

| Need | Page type | Content to prepare |
|---|---|---|
| Learn | Tutorial | A guided first success, with prerequisites and a visible result |
| Complete a task | How-to guide | A focused procedure for someone who already knows the basics |
| Look up information | Reference | Exact commands, units, properties, versions and limitations |
| Understand a choice | Explanation | Reasons, principles and trade-offs |
| Solve a problem | Troubleshooting | The symptom, checks and corrective action |

Keep lengthy explanation separate from the procedure. Link the two.
Retain the tutorial’s age-10 target, more accessible than the beginning of secondary school.
Do not remove a necessary measurement or limitation to simplify reading.

## Structure the manual progressively in DITA 1.3

Use [OASIS DITA 1.3 Technical Content Edition with Errata 02](https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part2-tech-content/dita-v1.3-errata02-os-part2-tech-content-complete.html) for the manual’s XML topics.
A topic addresses one specific question. A map connects topics.
Choose `concept` for an explanation, `task` for a procedure and `reference` for information to look up.
Diátaxis organizes reader needs; DITA organizes sources. Neither replaces plain-language rules.

Retain Markdown pages during conversion. Do not claim that a Markdown outline alone conforms to DITA.
Create complete French and English topics in the same change.
Validate each topic and map against the official grammars identified in the [DITA procedure](../dita/README.en.md).
Also check links, labels, commands and limitations in both languages.

XML validation does not establish accessibility of the published output.
After producing HTML or PDF, check rendering and the reader workflow.
The first batch does not convert the whole manual. The [initial bilingual PDF](../pdf/README.en.md) states its scope and limitations.

## Prepare the work

1. Identify the reader: beginner, contributor or model reviewer.
2. State what the reader will be able to do.
3. List the required tools, files and knowledge.
4. Explain new words before their first use.
5. Plan an image and a visible result for each important operation.

CAN-ASC-3.1:2025 guides communication around the audience’s needs: finding, understanding and using information.
Plan a review and a trial with intended readers.
Record difficulties and revise the document after the trial.
Refer especially to sections 12, 13 and 14 for structure, wording and presentation.

## Write the steps

The project uses these technical writing rules, adapted from Simple French:

- In French instructions, use the infinitive: « Ouvrir le fichier ».
- In English instructions, use a direct imperative: “Open the file.”
- Address readers as « vous » in French and “you” in English explanations.
- Give one main action per step, in the order the reader performs it.
- Aim for at most 20 words per instruction sentence and 25 per descriptive sentence.
- Use the same term for the same part or action.
- Put the condition before the action: “If the folder exists, choose another name.”
- Use the exact interface labels, even when they are in another language.
- Use “open” for a menu and “choose” for an option.
- For technical English, check vocabulary and rules against ASD-STE100, Issue 9.
- Prefer active voice and simple verbs.
- Keep French accents, including on capital letters and in names cited in English.
- Avoid indirect wording, unnecessary borrowed terms and long strings of nouns.

These sentence-length targets belong to the project’s writing profile, not WCAG criteria.
Simple French informs French writing; ASD-STE100 informs technical English.
A short sentence can still be difficult. Check its meaning with a reader.
Keep useful information even when that requires a longer explanation.

Use accurate tenses for test dates and past events.
Label assumptions as “estimate” or “to be checked” and explain why.
This avoids presenting uncertainty as fact.
The technical profile does not restrict the grammar taught in Quebec schools.

Write units with values: `0,30 m` in French prose and `0.30 m` in English prose.
Keep required syntax in code: `0.30`.
Do not translate paths, property names or commands.
Explain acronyms while preserving official Cadet checklist mnemonics.

## Keep terminology and languages consistent

Define each technical term and abbreviation at first use.
Consult the [bilingual glossary](../i18n/glossaire.md), then extend it when a new part appears.
Keep file names, commands, properties and units consistent in both workflows.

Change French and English in the same commit, meaning the same Git record.
If an older page has no translation, translate the revised passage and identify the untranslated remainder.
Do not present a partially translated page as complete.
Check both workflows with the same example, results and limitations.
Update the translation fingerprint only after this comparison.

In an error message, state the problem and give a possible action.
If the action depends on a condition, state that condition first.
Do not change technical identifiers to translate visible text.
In help text, use the label actually displayed and explain how to exit or go back.

## Build a task sheet

Use this structure for each new tutorial operation:

1. **Goal:** state the result in one sentence.
2. **Before starting:** list required tools and files.
3. **Understand:** explain words, measurements and the choice made.
4. **Act:** give numbered actions and the exact text to enter.
5. **See:** place an image near the action it shows.
6. **Check:** describe what should appear on screen.
7. **Correct:** explain what to do if the result differs.
8. **Find the evidence:** cite the reference, page and measurement limits.

For a photo measurement, record both reference points, the method and uncertainty.
A perspective photo does not directly provide a real length.
Place advanced details after the beginner pathway.
Keep a simple explanation available for complex passages, following the purpose of criterion 3.1.5.

## Prepare images and the page

- Keep a logical heading hierarchy.
- Give useful images alternative text. Explain their essential information in the surrounding text.
- Use empty alternative text for a decorative image.
- Add a caption naming the part, view and detail to observe.
- Do not communicate through colour alone. Add a word or marker.
- Provide copyable commands even when a screenshot shows them.
- Use descriptive links and simple tables with headers.
- Set the published page’s language and identify passages in another language.
- Check contrast, zoom, small-screen reading and keyboard navigation.
- Provide captions and text alternatives required by each video’s content.

These checks address criteria including 1.1.1, 1.3.1, 1.4.1, 1.4.3, 1.4.4, 1.4.10, 2.1.1, 2.4.4, 2.4.6, 3.1.1 and 3.1.2.
They do not replace a full WCAG 2.2 audit.
Do not claim AA or AAA compliance based only on this guide.

## Example: observe the new shell

**Goal:** recognize the nose, sides and junction behind the canopy.
**Before starting:** open the linked comparison on a screen where you can enlarge its images.

1. Open the [batch43 comparison](../construction/25-finitions-avant.md).
2. Observe the profile view below.
3. Locate the nose on the right, then the yellow junction behind the canopy.

![FlightGear profile: rounded nose on the right and yellow junction behind the canopy.](https://github.com/steveprudhomme/sw233-flightgear/releases/download/v0.1.0-alpha.1/apres-nez-profil.png)

*Figure 1 — FlightGear capture from pre-release 0.1.0-alpha.1. Shapes remain estimates.*

**Expected result:** distinguish these parts without using colour as the only clue.
If a part remains difficult to recognize, consult the detailed views in the same workshop.
This sheet is a writing example, not a new simulator test.

## Review before publication

- [ ] Goal, audience and prerequisites are explicit.
- [ ] Page type matches the need: tutorial, how-to guide, reference, explanation or troubleshooting.
- [ ] French and English are reviewed together, with the same examples and limitations.
- [ ] Conditions precede actions; labels match the interface.
- [ ] Licences and references retain their original text.
- [ ] Each step states the action and expected result.
- [ ] New words are explained and terms remain consistent.
- [ ] References identify the edition and passages used.
- [ ] Estimates are distinct from measurements and test results.
- [ ] Images, captions and alternative text provide the same useful information.
- [ ] Links and commands are checked.
- [ ] The published page passes applicable accessibility checks.
- [ ] A beginner tries the task and explains the result in their own words.
- [ ] Difficulties, corrections and pending trials are recorded.

For each trial, record the page, date, task and observed obstacles.
Write “not tested” for any pending check.
An automatic readability score proves neither understanding nor compliance.
Evaluate the documentation, not the reader’s school performance.

**Status of this translation:** local links and source tracking are checked. Reader trials and a published-page accessibility audit remain pending.

## Record the actual scope of the review

For each batch, record the files reviewed, commands run and checks still pending.
Distinguish “reviewed”, “automatically checked”, “tried in the interface” and “tried by a beginner”.
A result in one category does not validate the others.

The [writing review tracker](redaction/suivi.md) contains the inventory and required checks.
The complete published-page audit, STE dictionary check and ISO assessment remain open.
