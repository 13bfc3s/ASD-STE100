# 01 - Words: approved words, technical names, technical verbs

Every word in an STE text is one of three kinds: an approved word from the dictionary, a technical name (TN), or a technical verb (TV). Nothing else.

Lexicon files: [../lexicon/CONTEXT.md](../lexicon/CONTEXT.md). Category lists: [../lexicon/technical-names.md](../lexicon/technical-names.md), [../lexicon/technical-verbs.md](../lexicon/technical-verbs.md).

### STE-W-01 · Use only approved words, technical names and technical verbs
`severity: error` · `applies: all` · `check: lint UNAPPROVED_WORD, UNKNOWN_WORD; review`

A word that is not approved, and does not qualify as a TN or TV, is not STE. Replace it with an approved word or rewrite the sentence. The dictionary gives approved alternatives for many common unapproved words.

- ✗ Utilize the wrench to loosen the nut.
- ✓ Use the wrench to loosen the nut.
- ✗ Ensure that the valve is closed.
- ✓ Make sure that the valve is closed.

### STE-W-02 · Use an approved word only as its approved part of speech
`severity: error` · `applies: all` · `check: review`

Many English words are nouns and verbs, or adjectives and verbs. STE approves each word as one part of speech (sometimes more, as separate entries). Use only the approved one.

- ✗ Oil the bearing. (OIL is a noun: a technical name.)
- ✓ Apply oil to the bearing.
- ✗ Do not near the propeller. (NEAR is not a verb.)
- ✓ Do not go near the propeller.

### STE-W-03 · Use an approved word only with its approved meaning
`severity: error` · `applies: all` · `check: review`

An approved word has one approved meaning. Do not use it with another meaning, even if a general dictionary gives that meaning.

- ✗ Keep the cover close to the panel. (CLOSE with the meaning "near")
- ✓ Keep the cover near the panel.
- ✗ The pump runs on fuel. (RUN with the meaning "operate", where your dictionary does not approve it)
- ✓ The pump operates with fuel.

When you do not know the approved meaning, look it up. Do not guess.

### STE-W-04 · Use only the approved forms of verbs and adjectives
`severity: error` · `applies: all` · `check: lint UNKNOWN_WORD; review`

The dictionary lists the approved forms of each verb (for example, the simple present, simple past and past participle) and of each adjective (comparative and superlative forms only when listed). Do not make other forms.

- ✗ The new seal is more better.
- ✓ The new seal is better. (if BETTER is a listed form)
- ✗ The shaft is more longer than the housing.
- ✓ The shaft is longer than the housing. (if LONGER is a listed form; if not, give the dimension)

### STE-W-05 · Use a word as a technical name only if it is in a technical-name category
`severity: error` · `applies: all` · `check: review`

A technical name is a word or phrase that names a thing or a concept in one of the TN categories (for example: parts and components, tools, materials, systems, units of measurement, persons, documents). See [../lexicon/technical-names.md](../lexicon/technical-names.md).

1. Use a TN only when no approved word gives the same meaning.
2. Register each TN in `project/dictionary.csv` with its category.
3. Use the same TN for the same item everywhere (`STE-WP-01`).

- ✓ Remove the hydraulic pump. (HYDRAULIC PUMP: name of a component)
- ✗ Remove the gizmo. (slang; not a name in a TN category)

### STE-W-06 · Use a technical name only as a noun or a modifier, never as a verb
`severity: error` · `applies: all` · `check: review`

- ✗ Grease the fitting.
- ✓ Apply grease to the fitting.
- ✗ Torque the bolts to 25 N·m.
- ✓ Tighten the bolts to a torque of 25 N·m.
- ✓ Remove the grease gun. (GREASE as a modifier in a TN: correct)

### STE-W-07 · Use a word as a technical verb only if it is in a technical-verb category
`severity: error` · `applies: all` · `check: review`

A technical verb is a verb that has a technical meaning in one of the TV categories (for example, manufacturing processes, and computer processes and applications). See [../lexicon/technical-verbs.md](../lexicon/technical-verbs.md).

1. Use a TV only when no approved verb gives the same meaning.
2. Register each TV in `project/dictionary.csv` with its category.

- ✓ Ream the hole to 6.35 mm. (REAM: manufacturing process)
- ✓ Click OK. (CLICK: computer process)

### STE-W-08 · Use a technical verb only as a verb
`severity: error` · `applies: all` · `check: review`

- ✗ Do the reaming of the hole.
- ✓ Ream the hole.
- ✗ After the download, start the application. (DOWNLOAD as a noun)
- ✓ After you download the file, start the application.

### STE-W-09 · Use American English spelling
`severity: warn` · `applies: all` · `check: lint UNAPPROVED_WORD; review`

STE is based on American English. Use one spelling standard in all of the text. Record exceptions that your contract permits in `project/style.md`.

- ✗ Remove the aluminium cover from the centre panel.
- ✓ Remove the aluminum cover from the center panel.
