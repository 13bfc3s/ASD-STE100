# 02 - Noun clusters

A noun cluster is a group of nouns, or of nouns and adjectives, that act together as one name: "engine oil pressure indicator light". Long clusters are hard to read and hard to translate, because the relation between the words is not shown.

### STE-NC-01 · Do not make noun clusters of more than three words
`severity: error` · `applies: all` · `check: lint NOUN_CLUSTER; review`

Count the nouns and modifiers that stand together before the head noun, plus the head noun. Articles and numbers do not count.

- ✗ Examine the engine oil pressure indicator light. (five words)
- ✓ Examine the indicator light for the engine oil pressure. (three words, then a preposition phrase)
- ✗ Replace the main landing gear door actuator seal.
- ✓ Replace the seal of the door actuator on the main landing gear.

### STE-NC-02 · Make a long cluster clear with prepositions, a short name or hyphens
`severity: error` · `applies: all` · `check: review`

Use one of these methods, in this order of preference:

1. **Rewrite with prepositions** (OF, ON, FOR, IN). This shows the relation between the words.
2. **Long official technical name.** When a technical name of more than three words is the official name of a part (for example, in an illustrated parts catalog), write it in full at its first use in each section. After that, use a shorter name. Use the same shorter name everywhere (`STE-WP-01`).
3. **Hyphens.** Join words that act as one modifier: "low-pressure valve", "high-temperature seal". A hyphenated group counts as one word.

- ✓ "the air-conditioning control panel" (hyphenated modifier: three words)
- ✓ First use: "the passenger oxygen system control unit (POCU)". After that: "the POCU" (define the abbreviation, `STE-WP-05`).
