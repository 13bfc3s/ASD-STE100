# 08 - Punctuation and word counts

Use punctuation to make the structure of a sentence clear, not to join long sentences.

### STE-PU-01 · Do not use semicolons
`severity: error` · `applies: all` · `check: lint SEMICOLON`

A semicolon joins two sentences. Write two sentences, or use a vertical list.

- ✗ Remove the cover; discard the gasket.
- ✓ Remove the cover. Discard the gasket.

### STE-PU-02 · Use a colon only to introduce a vertical list or after a notice label
`severity: warn` · `applies: all` · `check: review`

- ✓ Make sure that these items are available:
- ✓ WARNING: …
- ✗ The result: a decrease in pressure.

### STE-PU-03 · Use parentheses only for references, identifiers, abbreviations and displayed text
`severity: warn` · `applies: all` · `check: lint PARENTHESES; review`

Do not put a sentence or an explanation in parentheses. Write it as a sentence.

- ✓ Remove the bolts (10).
- ✓ Refer to the wiring diagram (Figure 3).
- ✓ the passenger oxygen system control unit (POCU)
- ✗ Remove the cover (which is heavy, so get help).
- ✓ Get help to remove the cover. The cover is heavy.

### STE-PU-04 · Use a hyphen to join words that act as one modifier
`severity: advice` · `applies: all` · `check: review`

- ✓ a low-pressure switch, a quick-release pin, a 12-volt battery

### STE-PU-05 · Count words the same way every time
`severity: error` · `applies: all` · `check: lint SENTENCE_LENGTH`

This repository counts conservatively, so that a sentence that passes here does not fail an official count. `_tools/ste_lint.py` uses these rules:

| Item | Counts as |
|---|---|
| a word | 1 |
| a hyphenated group ("low-pressure", "O-ring") | 1 |
| a number ("25", "6.35", "1/4") | 1 |
| a unit symbol separated by a space ("N·m", "mm") | 1 |
| an identifier or part number ("M6x10", "AMM 32-11-00") | 1 for each group separated by a space |
| an abbreviation ("POCU") | 1 |
| each word of displayed text ("Select AUTO START") | 1 |
| punctuation | 0 |

The official specification counts some items (for example, a number and its unit, or a displayed text in quotes) as one word. Those rules give a lower count, so a sentence that passes the count here also passes the official count.
