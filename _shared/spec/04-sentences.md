# 04 - Sentences

These rules apply to every type of text. The length limits are in [05-procedures.md](05-procedures.md) (20 words) and [06-descriptive-writing.md](06-descriptive-writing.md) (25 words).

### STE-S-01 · Write short sentences, with one topic in each sentence
`severity: error` · `applies: all` · `check: lint SENTENCE_LENGTH; review`

A sentence that gives two topics is hard to read and hard to translate. Write two sentences.

- ✗ The filter removes particles from the fuel and the bypass valve opens if the filter becomes blocked, which prevents fuel starvation of the engine.
- ✓ The filter removes particles from the fuel. If the filter becomes blocked, the bypass valve opens. This prevents fuel starvation of the engine.

### STE-S-02 · Do not leave out words to make text shorter
`severity: error` · `applies: all` · `check: review`

Do not write in "telegraphic" style. Keep articles (A, AN, THE), the conjunction THAT, verbs and prepositions.

- ✗ Remove cover. Check gap correct.
- ✓ Remove the cover. Make sure that the gap is correct.
- ✗ Make sure valve closed.
- ✓ Make sure that the valve is closed.

Headings, table cells and labels can be shorter, but must not be ambiguous.

### STE-S-03 · Use a vertical list for complex text
`severity: warn` · `applies: all` · `check: lint LIST_CANDIDATE; review`

When a sentence gives three or more items, conditions or steps, put them in a vertical list. Introduce the list with a colon (`STE-PU-02`).

- ✗ Before you start the engine, make sure that the battery is connected, the fuel valve is open, the parking brake is set and the area behind the exhaust is clear.
- ✓ Before you start the engine, make sure that:
  - The battery is connected.
  - The fuel valve is open.
  - The parking brake is set.
  - The area behind the exhaust is clear.

### STE-S-04 · Use connecting words to join sentences that have related topics
`severity: advice` · `applies: all` · `check: review`

Short sentences can read as a disconnected list. Connecting words show the relation between them: BUT, THUS, AS A RESULT, IF, WHEN, AFTER, BEFORE, ALSO, FOR EXAMPLE. Confirm that each connecting word is approved in your dictionary.

- ✗ The valve is closed. The pressure increases.
- ✓ When the valve is closed, the pressure increases.
