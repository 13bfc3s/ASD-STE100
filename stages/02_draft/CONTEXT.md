# 02_draft - write the text in STE

One job: write every unit of the brief in STE, with the same technical meaning as the source.

## Inputs
- Working (this run): `../01_brief/output/brief.md`
- Working (this run): `../01_brief/input/` (the source text)
- Reference (every run): `../../_shared/quick-reference.md`
- Reference (every run): `../../_shared/project/dictionary.csv`
- Reference (every run): `../../_shared/project/style.md`
- Reference (when a rule needs detail): `../../_shared/rewriting-playbook.md`, then one `../../_shared/spec/` file

Do NOT load: `_shared/checklist.md` (that is the next stage's job), all of `spec/` at once, earlier runs.

## Process
1. If `brief.md` is missing, or `01_brief/output/check.md` does not say `pass` and no person approved the terms, stop and say which.
2. Write each unit in the order of the brief, by its type: procedures as numbered steps, descriptions as short paragraphs, safety instructions as WARNING or CAUTION with a command and a risk, notes as information only.
3. Use the terms in `project/dictionary.csv` exactly as registered. Use the short form after the first use when one is registered.
4. Where STE cannot keep the meaning of a source sentence, write the closest STE text and mark it `<!-- STE-FLAG: reason -->` for the review stage.
5. Run `python _tools/ste_lint.py stages/02_draft/output/draft.md --check-file stages/02_draft/output/check.md`.
6. Fix every error. Fix each warning, or add `<!-- STE-JUSTIFY: CHECK_ID reason -->` on the line after it. Run step 5 again until the verdict is `pass`.

## Outputs
- `draft.md` -> `output/`
- `check.md` -> `output/` (written by the linter)

## Check
`_tools/ste_lint.py` writes `output/check.md`. Its first line must be `pass` (no errors). The review stage reads the warnings and the justifications.
