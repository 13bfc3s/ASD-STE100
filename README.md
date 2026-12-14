# ASD-STE100 for agents

A reference workspace that LLM agents (and people) use to write and check technical text in ASD-STE100 Simplified Technical English (STE).

**Agents: start at [AGENTS.md](AGENTS.md).** It routes each task to the smallest set of files that the task needs.

## What is in it

| Part | Where | What it does |
|---|---|---|
| Rule set | `_shared/spec/` | 47 rules in the nine STE sections, each with an ID, a severity, how it is checked, and ✗/✓ examples |
| Quick reference | `_shared/quick-reference.md` | every rule and every substitution in one file; usable as a system prompt |
| Lexicon | `_shared/lexicon/` | working subset of approved words, 129 unapproved words and phrasal verbs with alternatives, technical-name and technical-verb tests |
| Project terms | `_shared/project/` | your product's technical names and verbs, and style decisions |
| Pipeline | `stages/01_brief` → `02_draft` → `03_review` | brief and terms → STE draft → judged review, each with a contract and a check |
| Checker | `_tools/ste_lint.py` | 21 pattern checks: length, vocabulary, verb forms, voice, clusters, notices, punctuation |
| Review aids | `_shared/checklist.md`, `rewriting-playbook.md`, `examples.md` | the checks a script cannot do, fixes by symptom, worked rewrites |

## Use it

Check a file (Python 3.8+, standard library only):

```bash
python _tools/ste_lint.py path/to/text.md
```

Check it strictly, and get JSON for an agent:

```bash
python _tools/ste_lint.py path/to/text.md --strict-vocab --json
```

Look up a rule:

```bash
python _tools/ste_lint.py --explain STE-P-01
```

Give an agent STE in one file: put `_shared/quick-reference.md` in its system prompt, or point it at the raw URL of that file.

For a full document, run the pipeline: put the source in `stages/01_brief/input/` and tell the agent "Run the STE pipeline. Read AGENTS.md."

## How it is built

The workspace follows the Interpretable Context Methodology (ICM): folders carry the order of work, each stage has a `CONTEXT.md` contract (inputs, process, outputs, check), and stable reference (`_shared/`) is kept apart from per-run output (`stages/*/output/`).

- `_shared/spec/*.md` is the one home of each rule. `_shared/rules.json` and `_shared/quick-reference.md` are generated: `python _tools/build.py`.
- `python _tools/build.py --check`, `python -I _tools/links.py` and `python -m unittest discover -s _tools/tests` run in CI.

## Status and authority

This is an unofficial guide. It restates the STE writing rules in its own words and does not reproduce the ASD-STE100 specification or its dictionary. The working lexicon is a subset, compiled from general STE practice: an agent must not certify full compliance against it. Read [NOTICE.md](NOTICE.md). To check against the official dictionary, put your licensed export in `_shared/lexicon/official/` (git-ignored).
