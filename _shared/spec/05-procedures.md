# 05 - Procedural writing

A procedure tells the reader to do something. Each step is an instruction. Write procedures so that the reader can do each step without reading the next one first.

### STE-P-01 · Write instructions of no more than 20 words
`severity: error` · `applies: procedure` · `check: lint SENTENCE_LENGTH`

Count words as given in [08-punctuation-and-word-counts.md](08-punctuation-and-word-counts.md) (`STE-PU-05`). The limit applies to each sentence in a step, and to safety instructions.

- ✗ Disconnect the electrical connector from the sensor on the left side of the gearbox and put a protective cap on each connector to prevent contamination. (25 words)
- ✓ Disconnect the electrical connector from the sensor on the left side of the gearbox. (14 words)
- ✓ Put a protective cap on the connector to prevent contamination. (10 words)

### STE-P-02 · Write one instruction in each sentence, unless the actions occur at the same time
`severity: error` · `applies: procedure` · `check: lint MULTI_INSTRUCTION; review`

Give each instruction its own step number. Two actions can be in one sentence only when the reader must do them at the same time.

- ✗ Remove the bolts and discard the washers.
- ✓ 1. Remove the bolts.
- ✓ 2. Discard the washers.
- ✓ Push and hold the TEST button. (two actions at the same time)
- ✓ Hold the cover when you remove the last bolt. (two actions at the same time)

### STE-P-03 · Write instructions in the imperative (command) form
`severity: error` · `applies: procedure` · `check: lint IMPERATIVE; review`

Start each instruction with a verb, or with a condition and then a verb (`STE-P-04`). Do not use "you must", "the technician will", or a passive statement for an instruction.

- ✗ The filter element must be replaced.
- ✓ Replace the filter element.
- ✗ The operator will then select AUTO.
- ✓ Select AUTO.

### STE-P-04 · Put a condition before the instruction, and separate them with a comma
`severity: error` · `applies: procedure` · `check: lint CONDITION_COMMA; review`

When an instruction applies only in a condition, write the condition first. The reader then knows whether to do the instruction before reading it.

- ✗ Replace the seal if it is damaged.
- ✓ If the seal is damaged, replace it.
- ✗ When the light is on release the button.
- ✓ When the light is on, release the button.

### STE-P-05 · Use notes only to give information, not instructions
`severity: error` · `applies: note` · `check: lint NOTE_INSTRUCTION; review`

A note gives information that helps the reader do a step: why, where, an alternative condition. A note must not contain an instruction or a safety risk. Put an instruction in a step. Put a risk in a WARNING or CAUTION (`STE-SI-04`).

- ✗ NOTE: Discard the O-ring.
- ✓ 4. Discard the O-ring.
- ✓ NOTE: The O-ring is a one-time-use part.

## Layout of a procedure

1. A title that names the task: "Removal of the fuel pump".
2. Preconditions (equipment, materials, safety conditions), as a list.
3. Safety instructions that apply to the full procedure.
4. Numbered steps. One instruction in each step. A safety instruction goes immediately before the step it applies to.
5. Sub-steps (a., b., c.) when a step has parts that the reader does in sequence.
