# ASD-STE100 workspace - the pipeline

The flow in one line: sort the source and its terms, write it in STE, review it against every rule.

| Stage | Job |
|---|---|
| [01_brief](stages/01_brief/CONTEXT.md) | classify text, register terms |
| [02_draft](stages/02_draft/CONTEXT.md) | write the text in STE |
| [03_review](stages/03_review/CONTEXT.md) | judge rules, fix, report |

Each stage's own `CONTEXT.md` holds its inputs, outputs and check.

Factory (stable, every run): `_shared/` — rule set (`spec/`), lexicon (`lexicon/`), project dictionary (`project/`).
Product (new each run): each stage's `output/`.

Status is whatever exists: a stage is complete when its `output/` holds an artifact and any `check.md` there says `pass`. The `.gitkeep` placeholder does not count.

## Two checks, two jobs

| Check | Catches | Cannot catch |
|---|---|---|
| `_tools/ste_lint.py` (script) | sentence and paragraph length, unapproved words and phrasal verbs, -ing forms, perfect and progressive tenses, passive candidates, semicolons, contractions, notice structure | approved meaning, part of speech, one topic per sentence, technical accuracy |
| `stages/03_review` (agent or person) | everything the script cannot, by the checklist in [_shared/checklist.md](_shared/checklist.md) | — |

A text is STE only when both pass.
