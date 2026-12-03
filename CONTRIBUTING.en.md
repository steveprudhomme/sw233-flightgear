# Contributing

[Français](CONTRIBUTING.md) · English

Discuss major changes in an issue before coding. Create a short-lived branch and open a pull request.
Explain the problem, the resulting behaviour and the checks performed.
French and English are welcome. Follow CODE_OF_CONDUCT.md in all discussions.

## Quality and provenance

- Use four spaces for XML and Python, two for YAML, UTF-8 encoding and LF line endings.
- Keep units and sign conventions explicit.
- Comment calculations, assumptions and complex sections in French and English.
  Explain design decisions, then synchronize the tutorial recipes.
- Give each new coefficient a source, status and justification in docs/sources.md.
  Status may be measured, derived, historical or assumed.
- Do not copy code, textures or models with an unknown licence.
- Do not add build/, archives, logs or Python environments.
- Add behaviour tests for changes to the flight dynamics model (FDM), and update CHANGELOG.md.
  A successful loading test does not establish aircraft fidelity.
- Disclose AI assistance and verify its results before submission.

## Local checks

```sh
python -m pip install -r requirements-dev.txt
python tools/check.py
python -m ruff check .
python -m unittest discover -s tests -v
```

## Commits and DCO

Keep each commit focused. Use `docs:`, `feat:`, `fix:` or `test:` followed by a description.
Use `Fixes #123` only when the issue exists and the change actually resolves it.
Read the [Developer Certificate of Origin 1.1](https://developercertificate.org/).
Use your real identity or a consistent contribution identity and a verifiable address for each sign-off.
A GitHub noreply address is accepted.

```sh
git commit -s -m "fix: corriger le signe de la commande de direction"
```

`Signed-off-by:` is a DCO attestation, not a cryptographic signature.
Only sign off contributions you are authorized to submit under GPL-3.0-only.
Automated checks validate the trailer on every proposed commit. The maintainer also reviews provenance.
Avoid squashing commits when this would remove attestations.

The [VERSION](VERSION) file identifies the version being prepared. See the [SemVer policy](VERSIONING.en.md).

## Writing documentation

Apply the [accessible writing guide](docs/en/guide-redaction.md) to all documentation, forms and interface text.
Review older pages in batches using the [writing review tracker](docs/en/redaction/suivi.md).
Update French and English in the same commit.
Keep exact interface labels and put conditions before actions.

Use the guide’s review checklist. Record completed checks and those still pending.
Editorial review is not a WCAG audit, complete STE check or ISO assessment.

## Publish the manual

Change FR/EN DITA maps and topics together. Follow the [publication guide](docs/dita/publishing/README.en.md).
One command per language produces PDF, HTML5, man and GNU Info. No LaTeX engine is required.
Preserve illustrations, captions, examples and references. Validate official DTDs before checking each reader.
Publish only complete outputs; include evidence of checks and their limits.
