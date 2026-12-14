# 00 - About STE: scope, principles, how to read the rules

ASD-STE100 Simplified Technical English (STE) is a controlled language for technical documentation. It started in the aerospace industry for maintenance documentation. It is now used for any technical text whose readers must do or understand something without error: maintenance and operation manuals, work instructions, software documentation, safety information.

STE has two parts:

1. **Writing rules.** They control grammar and style: verb forms, sentence length, sentence structure, noun clusters, punctuation, procedures, descriptions and safety instructions.
2. **A dictionary.** It controls vocabulary: which words are approved, with which part of speech, which meaning and which forms. It also lists common unapproved words with approved alternatives.

Words that are specific to a product or domain are permitted when they qualify as **technical names (TN)** or **technical verbs (TV)**. See [01-words.md](01-words.md).

## The principles behind every rule

| Principle | What it means for the writer |
|---|---|
| One word, one meaning | An approved word has one approved meaning. Do not use it with other meanings. |
| One word, one part of speech | An approved word is approved as one part of speech (for example, a verb). Do not use it as another. |
| Short and simple | Short sentences, simple verb forms, no complex structures. |
| One instruction, one sentence | Each step tells the reader to do one thing. |
| Consistent | One term for one item, everywhere. |
| No inference | The reader must not guess. Make all information explicit. |

## Text types

Every unit of text is one of these types. The type decides which limits apply.

| Type | Purpose | Sentence limit | Key rules |
|---|---|---|---|
| Procedure | tells the reader to do something | 20 words | `STE-P-*`, imperative, active voice |
| Description | gives information | 25 words | `STE-D-*`, max 6 sentences a paragraph |
| Safety instruction | warns of risk to persons (WARNING) or equipment (CAUTION) | 20 words (it is an instruction) | `STE-SI-*` |
| Note | gives information that is not a safety instruction | 25 words | `STE-P-05`: no instructions in notes |
| Heading, title, label, table cell | identifies content | not counted | words and noun-cluster rules still apply |

When a text mixes types, split it. A procedure step that also explains something becomes a step plus a note or a short description before the procedure.

## Severity used in this repository

| Severity | Meaning | Effect on release |
|---|---|---|
| `error` | breaks an STE writing rule | blocks release |
| `warn` | probably breaks a rule; needs judgment | resolve or justify in the review report |
| `advice` | recommended practice | optional |

## Rule format

Each rule in `spec/` has this shape, which `_tools/build.py` parses:

```
### STE-X-NN · Rule statement
`severity: error` · `applies: procedure` · `check: lint CHECK_ID`
```

- `applies`: `all`, `procedure`, `description`, `safety`, `note`.
- `check`: `lint CHECK_ID` (the linter finds it), `review` (a person or agent must judge it), or both.

## Spelling and language

STE is based on American English. Use American English spelling unless your contract says otherwise. Record the decision in `project/style.md` (see [setup/questionnaire.md](../../setup/questionnaire.md)).

## Issues of the specification

The specification is revised from time to time. Each new issue can add or remove dictionary entries and change rule numbers. This repository follows the nine-section structure of the specification and gives each rule its own stable ID. Read [NOTICE.md](../../NOTICE.md) before you cite official rule numbers.
