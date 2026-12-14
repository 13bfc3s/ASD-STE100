# 03_review - judge rules, fix, report

One job: check the draft against every rule that a script cannot check, fix what fails, and report the result.

This stage also reviews text that someone else wrote. Then put that text in `output/final.md` and start at step 2.

## Inputs
- Working (this run): `../02_draft/output/draft.md`
- Working (this run): `../02_draft/output/check.md`
- Working (this run): `../01_brief/input/` (the source, to confirm the meaning)
- Reference (every run): `../../_shared/checklist.md`
- Reference (every run): `../../_shared/project/dictionary.csv`
- Reference (every run): `../../_shared/lexicon/CONTEXT.md` (precedence, and what an unknown word means)
- Reference (when a rule is in doubt): one `../../_shared/spec/` file
- Template: `../../_templates/review.md`

Do NOT load: the brief's working notes beyond the term list, earlier runs, all of `spec/` at once.

## Process
1. If `draft.md` is missing, or `02_draft/output/check.md` does not start with `pass`, stop and say which.
2. Copy `draft.md` to `output/final.md` and `_templates/review.md` to `output/review.md`.
3. Go through `checklist.md` item by item, for each unit. Record each failure in `review.md`: unit, rule ID, the text, the fix.
4. Apply each fix to `final.md`. Resolve each `STE-FLAG` and `STE-JUSTIFY` comment, then delete it.
5. Compare each unit of `final.md` with the source. Record any change of meaning as a finding, and correct it.
6. Run `python _tools/ste_lint.py stages/03_review/output/final.md --strict-vocab --json` and copy the summary into `review.md`. Each UNKNOWN_WORD must be replaced, registered as a TN or TV, or confirmed in the official dictionary.
7. Fill in the compliance statement in `review.md`. Name the lexicon (`working` or `official`) that the linter reported.

## Outputs
- `final.md` -> `output/`
- `review.md` -> `output/` (machine form, if a tool asks for it: `../../_shared/schemas/review-report.schema.json`)

## Check
A second reader (a person, or a model that did not write the draft) reads `final.md` against the source and confirms that no technical meaning changed. Then `review.md` must show zero open findings and a linter verdict of `pass`. The reader writes `output/check.md`: first line `pass`, or `fail: <the open findings>`.
