# Write documentation that is easy to use

[Français](../guide-redaction.md) · English

**Audience:** documentation contributors. **Goal:** prepare clear instructions and record their checks.
**Before starting:** know the task you will explain and locate its source files and evidence.

Since 17 November 2026, this project applies these rules to new documentation and revised passages.
The tutorial is intended for a 10-year-old discovering the project.
Other documents identify their audience and required knowledge.
This English adaptation retains the French guide’s purpose. Language-specific rules are identified below.

## Choose references

| Reference | Project use | Limit |
|---|---|---|
| [WCAG 2.2 in French](https://www.w3.org/Translations/WCAG22-fr-20260922/) | Structure pages and make content accessible | Check the published page, not only Markdown |
| [Understanding criterion 3.1.5](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) | Supply a simple explanation of complex text | This AAA criterion uses lower-secondary reading ability, not age 10 |
| [CAN-ASC-3.1:2025](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair?mode=full-html) | Organize writing and testing with readers | A completed checklist alone does not prove compliance |
| [French in Quebec elementary schools](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/primaire/francais-langue-enseignement) | Choose explanations suited to elementary learning | Age does not guarantee the same reading ability |
| [French in Quebec secondary schools](https://www.quebec.ca/education/prescolaire-primaire-et-secondaire/programmes-formations-evaluation/programme-formation-ecole-quebecoise/secondaire/francais-langue-enseignement) | Prepare additional technical explanations | Do not require this level for the beginner pathway |
| [Simple French](https://github.com/quantumsheep/simple-french) | Keep vocabulary consistent and simplify technical instructions | Independent MIT-licensed project, not the official GIFAS guide |

Consult Quebec programs, learning progressions and evaluation frameworks.
The [resource inventory](../references/ressources-redaction.md) lists the 14 links and their fingerprints.
The French source records updated programs for familiarization in 2026–2027 and mandatory implementation from the 2027–2028 school year.
Identify the edition used; do not mix it with earlier programs.
These French-language education references inform the French pathway. They are not an English reading-level certification.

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
- Prefer active voice and simple verbs.
- Keep French accents, including on capital letters and in names cited in English.
- Avoid indirect wording, unnecessary borrowed terms and long strings of nouns.

These sentence-length targets come from the project’s Simple French profile, not WCAG.
They are writing targets in the English adaptation, not a claim that Simple French defines an English standard.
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
