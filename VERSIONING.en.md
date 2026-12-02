# Project versioning

[Français](VERSIONING.md) · English

The project has used [SemVer 2.0.0](https://semver.org/) since **0.1.0-alpha.1**.
`VERSION` contains the reference version without a v prefix.
The GitHub tag adds this prefix, for example `v0.1.0-alpha.1`. Earlier tags remain unchanged.

## Reading the number

Think of three counters: **MAJOR.MINOR.PATCH**.
After version 1.0.0, an incompatible change increments MAJOR, a compatible feature increments MINOR,
and a compatible fix increments PATCH. Counters to the right reset to zero.
Never replace an already published version.

The model is still experimental. The initial `0` indicates this status.
In `0.1.0-alpha.1`, `alpha.1` identifies the first published trial toward 0.1.0.
Trials for that same target proceed through alpha.2 and potentially beta.1 and rc.1 before 0.1.0.
Before 1.0.0, our convention reserves a minor change, such as 0.2.0, for new features or incompatible changes.
A patch, such as 0.1.1, contains only compatible fixes.
SemVer does not guarantee stability during this initial phase. Explain each incompatibility.

## Public contract

The contract includes the `sw233` identifier, the `Aircraft/SW233` path, documented launcher options,
commands and properties exposed in the tutorial, and documented installation requirements.
The generator’s internal details are not a stable interface.
The version number does not certify flight fidelity or suitability for real training.
Version 1.0.0 will require a stable contract and the associated validation.

## Publishing, step by step

1. Choose the version for the changes and describe its contents in CHANGELOG.
2. Update VERSION, aircraft-version in sw233-set.xml and its chapter04 recipe.
3. Run the tests and rebuild the tutorial. Packaging rejects a mismatch.
4. Commit, build the package and verify its manifest and images.
5. Publish a tag consisting of v followed by the version, with the sw233-NUMERO.zip package.
6. Mark alpha, beta and rc versions as prereleases on GitHub.
   Never replace a published file. Use a new version for any correction.

VIS and BC43 identifiers and workshop numbers help locate work. They are not software versions.
