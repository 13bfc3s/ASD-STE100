# _shared - the factory: rules, lexicon, project terms

One job: hold the stable reference that every run obeys. Load only the file a task needs.

## Load order

1. Always first: [quick-reference.md](quick-reference.md) (generated; every rule in one line, every substitution).
2. When a rule needs detail: the one `spec/` file for its section.
3. When a word is in doubt: [lexicon/CONTEXT.md](lexicon/CONTEXT.md), then the one CSV it names.
4. Every run on a project: `project/dictionary.csv` (technical names and verbs for this product).

## Shelf

| File | Section | Rule IDs |
|---|---|---|
| [spec/00-about-ste.md](spec/00-about-ste.md) | scope, principles, severity, text types | — |
| [spec/01-words.md](spec/01-words.md) | words, technical names, technical verbs | `STE-W-*` |
| [spec/02-noun-clusters.md](spec/02-noun-clusters.md) | noun clusters | `STE-NC-*` |
| [spec/03-verbs.md](spec/03-verbs.md) | verb forms, voice, phrasal verbs, modals | `STE-V-*` |
| [spec/04-sentences.md](spec/04-sentences.md) | sentences | `STE-S-*` |
| [spec/05-procedures.md](spec/05-procedures.md) | procedural writing | `STE-P-*` |
| [spec/06-descriptive-writing.md](spec/06-descriptive-writing.md) | descriptive writing | `STE-D-*` |
| [spec/07-safety-instructions.md](spec/07-safety-instructions.md) | warnings and cautions | `STE-SI-*` |
| [spec/08-punctuation-and-word-counts.md](spec/08-punctuation-and-word-counts.md) | punctuation, word counts | `STE-PU-*` |
| [spec/09-writing-practices.md](spec/09-writing-practices.md) | consistency, clarity | `STE-WP-*` |
| [rewriting-playbook.md](rewriting-playbook.md) | before/after patterns, by symptom | — |
| [checklist.md](checklist.md) | the review checklist (stage 03) | all |
| [examples.md](examples.md) | three worked rewrites | — |
| [rules.json](rules.json) | generated rule register, for tools | all |
| [schemas/review-report.schema.json](schemas/review-report.schema.json) | JSON shape of a review report | — |

`spec/*.md` is the one home for each rule. `rules.json` and `quick-reference.md` are built from it by `python _tools/build.py`. Never edit them by hand.

Do NOT load: the whole `spec/` folder for a single question, or `stages/*/output/` from earlier runs.
