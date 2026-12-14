# checklist - the review, item by item

Stage 03 uses this list. Check each unit of the text against each item that applies to its type. Items marked **(lint)** are also found by `_tools/ste_lint.py`; check them again here only where the linter gave a warning.

## A. Every unit

1. Every word is an approved word, a registered TN or a registered TV. (`STE-W-01`) **(lint, partial)**
2. Each approved word has its approved part of speech: no noun used as a verb, no adjective used as a verb. (`STE-W-02`)
3. Each approved word has its approved meaning. When in doubt, look it up; do not guess. (`STE-W-03`)
4. Only approved forms of verbs and adjectives: no unlisted comparatives. (`STE-W-04`)
5. Each TN and TV is in a category and in `project/dictionary.csv`. TNs are nouns or modifiers only; TVs are verbs only. (`STE-W-05` to `STE-W-08`)
6. No noun cluster of more than three words. (`STE-NC-01`, `STE-NC-02`) **(lint, heuristic)**
7. Only approved verb forms: no perfect, progressive or conditional forms; no -ing forms outside a TN. (`STE-V-01` to `STE-V-03`) **(lint)**
8. Active voice. A passive form is acceptable only in a description where the doer is not known or not important, or as an adjective that gives a condition. (`STE-V-04`) **(lint, candidates)**
9. Actions are verbs, not nouns with DO, MAKE or PERFORM. (`STE-V-05`) **(lint, partial)**
10. No phrasal verbs. No SHALL, SHOULD, MIGHT, WOULD, OUGHT. (`STE-V-06`, `STE-V-07`) **(lint, partial)**
11. One topic in each sentence. (`STE-S-01`)
12. No words left out: articles, THAT after MAKE SURE and SHOW, verbs. (`STE-S-02`)
13. Three or more items are in a vertical list. (`STE-S-03`)
14. No semicolons. Colons only before a list or after a label. Parentheses only for references, identifiers, abbreviations, displayed text. (`STE-PU-01` to `STE-PU-03`) **(lint, partial)**
15. One term for one item, everywhere. Specific values, not vague words. No slang, jargon, idioms or contractions. (`STE-WP-01` to `STE-WP-03`)
16. Each pronoun refers clearly to one noun. Each abbreviation is defined at first use. (`STE-WP-04`, `STE-WP-05`)

## B. Procedures

17. No sentence has more than 20 words. (`STE-P-01`) **(lint)**
18. One instruction in each sentence; two only if the actions occur at the same time. (`STE-P-02`) **(lint, candidates)**
19. Each instruction is in the imperative. (`STE-P-03`) **(lint, candidates)**
20. A condition comes before its instruction, followed by a comma. (`STE-P-04`) **(lint, partial)**
21. Steps are in the sequence that the reader does them, numbered.

## C. Descriptions and notes

22. No sentence has more than 25 words. (`STE-D-01`) **(lint)**
23. One topic in each paragraph; the topic sentence comes first. (`STE-D-02`)
24. No paragraph has more than six sentences. (`STE-D-03`) **(lint)**
25. The information is in a logical sequence, with headings and lists. (`STE-D-04`)
26. Notes give information only: no instructions, no risks. (`STE-P-05`) **(lint, partial)**

## D. Safety instructions

27. The type is correct: WARNING for persons, CAUTION for equipment. (`STE-SI-01`)
28. It starts with a clear, simple command. (`STE-SI-02`) **(lint)**
29. It gives a short, specific explanation of the risk. (`STE-SI-03`) **(lint, partial)**
30. It is immediately before the step it applies to, or before step 1 if it applies to all steps. It is not in a note. (`STE-SI-04`)

## E. Meaning

31. Each unit gives the same technical information as the source: values, sequence, conditions, limits, part names.
32. Nothing in the source was left out. Each `STE-FLAG` is resolved.
