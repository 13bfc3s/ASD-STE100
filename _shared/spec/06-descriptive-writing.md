# 06 - Descriptive writing

Descriptive text gives information: how a system operates, what a component does, why a procedure is necessary. It must be easy to read and easy to find.

### STE-D-01 · Write descriptive sentences of no more than 25 words
`severity: error` · `applies: description` · `check: lint SENTENCE_LENGTH`

Notes are descriptive text and have the same limit. Count words as given in `STE-PU-05`.

- ✗ The fuel control unit, which is installed on the accessory gearbox, meters the quantity of fuel that goes to the engine in relation to the throttle position and the engine speed. (31 words)
- ✓ The fuel control unit is installed on the accessory gearbox. It meters the quantity of fuel that goes to the engine. The quantity changes with the throttle position and the engine speed.

### STE-D-02 · Give each paragraph one topic, and start it with the topic sentence
`severity: error` · `applies: description` · `check: review`

The first sentence of the paragraph tells the reader what the paragraph is about. The other sentences give details of that topic only.

- ✓ "The hydraulic system has two pumps. The engine-driven pump supplies pressure during normal operation. The electric pump supplies pressure when the engine is stopped."

### STE-D-03 · Write no more than six sentences in a paragraph
`severity: error` · `applies: description` · `check: lint PARAGRAPH_LENGTH`

When a topic needs more than six sentences, divide it into two topics with a heading or a list.

### STE-D-04 · Give information in a logical sequence, and make the structure visible
`severity: warn` · `applies: description` · `check: review`

- Go from the general to the specific, or follow the sequence of operation.
- Use headings, vertical lists and tables to show structure.
- Give key words first, so that the reader can find information quickly.
- Use the active voice as much as possible (`STE-V-04`).
