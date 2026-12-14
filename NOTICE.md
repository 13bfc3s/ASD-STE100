# Notice — status of this repository

This repository is an independent, unofficial guide to ASD-STE100 Simplified Technical English. It is not published, reviewed or endorsed by ASD (AeroSpace, Security and Defence Industries Association of Europe) or by the Simplified Technical English Maintenance Group (STEMG).

## What this repository is

- A restatement, in its own words, of the writing rules of ASD-STE100, grouped by the nine sections that the specification uses (words, noun clusters, verbs, sentences, procedures, descriptive writing, safety instructions, punctuation and word counts, writing practices).
- A working lexicon: a subset of common approved words and a list of common unapproved words with approved alternatives. It is compiled from general knowledge of STE practice. It is not the official dictionary.
- Tools and an agent workflow that apply the rules.

## What this repository is not

- It does not reproduce the ASD-STE100 specification or its dictionary.
- Its rule IDs (`STE-W-01`, `STE-P-01` …) are this repository's own. Official rule numbers can differ between issues of the specification. When a contract asks for official rule numbers, take them from your copy of the current issue.

## Authority

The official ASD-STE100 specification is the only authority. ASD distributes it through the STEMG website (asd-ste100.org). If this repository and the official specification disagree, the specification is correct. Report the difference as an issue so that the repository can be corrected.

To check against the official dictionary, export it to CSV under `_shared/lexicon/official/` (that folder is git-ignored, so licensed content is not committed). `_tools/ste_lint.py` then uses it in place of the working lexicon. See [_shared/lexicon/CONTEXT.md](_shared/lexicon/CONTEXT.md).

"ASD-STE100" and "Simplified Technical English" are used here only to identify the standard.
