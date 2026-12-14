# lexicon - which words an STE text can use

One job: answer "can I use this word, and how?" Load only the file the question needs.

## Files

| File | Holds | Use it when |
|---|---|---|
| [unapproved.csv](unapproved.csv) | common unapproved words, phrases and phrasal verbs, with approved alternatives | a word looks wordy, formal, vague, British or phrasal |
| [approved.csv](approved.csv) | a working subset of approved words: part of speech, meaning, forms | you must confirm a common word |
| [technical-names.md](technical-names.md) | technical-name (TN) categories and the test for a TN | a noun is not in `approved.csv` |
| [technical-verbs.md](technical-verbs.md) | technical-verb (TV) categories and the test for a TV | a verb is not in `approved.csv` |
| `../project/dictionary.csv` | this project's registered TN and TV | every run |
| `official/` (git-ignored, optional) | your licensed export of the official dictionary | you must certify compliance |

## Status of the working lexicon

`approved.csv` and `unapproved.csv` are compiled from general knowledge of STE practice. They are not the official dictionary, and they are not complete.

- An entry in `unapproved.csv` is a safe rewrite: the alternative is plain, approved STE.
- An entry in `approved.csv` is a strong default. Confirm it in the official dictionary before you certify a text.
- A word in neither file is **unknown**, not approved. Find an approved alternative, or register it as a TN or TV if it qualifies.

## Precedence

1. `official/approved.csv` and `official/unapproved.csv`, if present. They replace the working files.
2. `../project/dictionary.csv` (TN and TV for this project).
3. `approved.csv` and `unapproved.csv` (working lexicon).

## CSV formats

`approved.csv`: `word,pos,meaning,forms`

- `pos`: `v` verb, `n` noun, `adj` adjective, `adv` adverb, `prep` preposition, `conj` conjunction, `pron` pronoun, `art` article, `num` number.
- `forms`: approved inflected forms separated by `|`. When empty, the linter accepts the regular forms: verbs `-s`, `-ed`; nouns `-s`.

`unapproved.csv`: `term,pos,rule,use_instead,example_bad,example_good`

- `term` can be one word or a phrase. The linter also finds the regular inflections of the first word.
- `rule`: the rule ID the term breaks (`STE-W-01`, `STE-V-06`, `STE-V-07`, `STE-W-09`, `STE-WP-07`).
- `use_instead`: approved words in CAPITALS, separated by ` / `.

Lines that start with `#` are comments.

## The official overlay

To check against the official dictionary, put two files in `official/`:

- `official/approved.csv`, same columns as `approved.csv`.
- `official/unapproved.csv`, same columns as `unapproved.csv`.

The folder is git-ignored. Do not commit licensed content. `_tools/ste_lint.py` reports which lexicon it used in its summary.
