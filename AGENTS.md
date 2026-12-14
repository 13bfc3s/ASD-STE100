# ASD-STE100 workspace — write and check Simplified Technical English

Agents use this workspace to write, rewrite and review technical text so that it obeys ASD-STE100 Simplified Technical English (STE). A compliant text and its review report leave it.

## Where things live

| Folder | What it holds |
|---|---|
| `_shared/` | factory: the rule set, lexicon, project dictionary. Router: [_shared/CONTEXT.md](_shared/CONTEXT.md) |
| `stages/` | the pipeline, in order: [CONTEXT.md](CONTEXT.md) |
| `_templates/` | blank starters: brief, review report, project dictionary |
| `_tools/` | `ste_lint.py` (checker), `build.py` (regenerates indexes), `links.py` |
| `setup/` | one-time project configuration: [questionnaire](setup/questionnaire.md) |

## Route by task

| If the task is | Read | Then stop at |
|---|---|---|
| a short text (one sentence to one page) | [_shared/quick-reference.md](_shared/quick-reference.md) | `python _tools/ste_lint.py FILE` passes |
| a full document or a rewrite of a source | [stages/01_brief](stages/01_brief/CONTEXT.md) | each stage's check |
| a review of text someone else wrote | [stages/03_review](stages/03_review/CONTEXT.md) | `review.md` written |
| a question about one rule | [_shared/CONTEXT.md](_shared/CONTEXT.md) → one `spec/` file | the answer, with the rule ID |
| a new project or product | [setup/questionnaire.md](setup/questionnaire.md) | `_shared/project/` filled in |
| status | scan `stages/*/output/` and each `check.md` | report what exists |

## The rules for agents

1. Cite rules by ID (`STE-P-01`). IDs are this repository's; see [NOTICE.md](NOTICE.md).
2. Never certify full compliance against the working lexicon alone. Say which lexicon you checked against.
3. Keep the meaning of the source. If STE cannot say it, flag it; do not drop it.
4. Generated files (`_shared/rules.json`, `_shared/quick-reference.md`) change only through `python _tools/build.py`.
5. Nothing moves to the next stage until the last stage's check passes.
