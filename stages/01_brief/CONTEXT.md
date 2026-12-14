# 01_brief - classify text, register terms

One job: sort the source into text types and find every term that STE needs a decision on, before any writing starts.

## Inputs
- Working (this run): `input/` (the source text: Markdown or plain text, one or more files)
- Reference (every run): `../../_shared/spec/00-about-ste.md` (text types)
- Reference (every run): `../../_shared/lexicon/technical-names.md`
- Reference (every run): `../../_shared/lexicon/technical-verbs.md`
- Reference (every run): `../../_shared/project/dictionary.csv`
- Reference (every run): `../../_shared/project/style.md`
- Template: `../../_templates/brief.md`

Do NOT load: the `spec/` files for sections 01 to 09, the lexicon CSVs, earlier runs.

## Process
1. If `input/` holds no source file, stop and say so.
2. Copy `_templates/brief.md` to `output/brief.md`.
3. Divide the source into units (a heading, a paragraph, a step, a notice). Give each unit an ID (`U01`, `U02` …) and a type: procedure, description, safety, note. A unit that mixes types gets one row for each part.
4. List each noun or verb that is not a common English word: part names, tools, materials, software terms, process verbs, abbreviations. For each, decide with the tests in `technical-names.md` and `technical-verbs.md`: TN (with category), TV (with category), or REWRITE (an approved word exists).
5. Write every new TN and TV to `output/terms.csv` in the columns of `_shared/project/dictionary.csv`. Do not edit the project dictionary in this stage.
6. List in the brief any source content whose meaning is unclear. The draft stage must not guess it.

## Outputs
- `brief.md` -> `output/`
- `terms.csv` -> `output/`

## Check
A person reads `terms.csv` and approves or corrects each term, then appends the approved rows to `_shared/project/dictionary.csv`. In an unattended run, the agent checks that every row has a kind (TN or TV) and a category number that exists in the category tables, appends the rows, and writes `output/check.md`: first line `pass`, or `fail: <the rows without a valid category>`.
