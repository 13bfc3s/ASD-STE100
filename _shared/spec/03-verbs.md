# 03 - Verbs

STE uses a small set of simple verb forms. Complex verb forms are hard to read and translate, and often hide who does the action.

## Approved verb forms

| Form | Example | Use |
|---|---|---|
| Infinitive | to remove | after another verb or for purpose: "Use a brush to remove the dirt." |
| Imperative (command) | Remove | every instruction |
| Simple present | removes, remove | descriptions, conditions |
| Simple past | removed | descriptions of past events, when necessary |
| Past participle, as an adjective | removed (the removed part) | after a noun, or after BE / BECOME |
| Future | will remove | descriptions of a result: "The valve will open." |

Not approved: perfect tenses (has removed, had removed), progressive tenses (is removing), conditional forms (would remove), and combinations (will have been removed).

### STE-V-01 · Use only the approved verb forms
`severity: error` · `applies: all` · `check: lint PERFECT_TENSE, PROGRESSIVE`

- ✗ The pump is operating at full pressure.
- ✓ The pump operates at full pressure.
- ✗ The technician has removed the cover.
- ✓ The technician removed the cover. / The cover is removed.

### STE-V-02 · Use the past participle only as an adjective, never with HAVE
`severity: error` · `applies: all` · `check: lint PERFECT_TENSE`

The past participle is approved as an adjective: after a noun ("the specified torque"), or after BE or BECOME ("the valve is closed"). Do not use it with HAVE to make a tense.

- ✗ If you have installed the filter, close the cover.
- ✓ If the filter is installed, close the cover.
- ✓ Discard the damaged seal.

### STE-V-03 · Use the -ing form only as a modifier in a technical name
`severity: error` · `applies: all` · `check: lint ING_FORM`

Do not use the -ing form as a verb, as a noun (gerund) or to start a clause. It is permitted only inside a technical name: "landing gear", "cooling fan", "mounting bracket".

- ✗ Before installing the panel, clean the surface.
- ✓ Before you install the panel, clean the surface.
- ✗ Cleaning the filter prevents blockage.
- ✓ If you clean the filter, you prevent blockage. / A clean filter prevents blockage.
- ✗ Tighten the bolts, making sure that the gap stays equal.
- ✓ Tighten the bolts. Make sure that the gap stays equal.

Words that end in -ing but are not verb forms (DURING, THING, RING, STRING) are not affected.

### STE-V-04 · Use the active voice
`severity: error` · `applies: all` · `check: lint PASSIVE; review`

- In procedures, always use the active voice (the imperative).
- In descriptions, use the active voice as much as possible. Use the passive only when the doer is not known or is not important, and the result is the important information.

The linter flags candidates. A past participle used as an adjective to give a condition is correct and is not passive voice: "Make sure that the valve is closed."

- ✗ The cover must be removed by the technician.
- ✓ Remove the cover.
- ✗ The pressure is controlled by the regulator.
- ✓ The regulator controls the pressure.
- ✓ The unit is sealed at the factory. (description; the doer is not important)

### STE-V-05 · Use a verb, not a noun, to give an action
`severity: error` · `applies: all` · `check: lint NOMINALIZATION; review`

Do not hide an action in a noun ("installation", "adjustment", "inspection") with a weak verb ("do", "make", "perform", "carry out").

- ✗ Make an adjustment to the linkage.
- ✓ Adjust the linkage.
- ✗ Perform an inspection of the hose.
- ✓ Examine the hose.

### STE-V-06 · Do not use phrasal verbs
`severity: error` · `applies: all` · `check: lint UNAPPROVED_WORD; review`

A phrasal verb is a verb plus a particle (UP, OUT, OFF, ON, IN, DOWN …) whose meaning is different from the meanings of its parts. Use one approved verb.

- ✗ Carry out the test.
- ✓ Do the test.
- ✗ Turn off the pump.
- ✓ Stop the pump. / Set the PUMP switch to OFF.
- ✗ Find out the cause of the leak.
- ✓ Find the cause of the leak.

A verb followed by a preposition with its literal meaning is not a phrasal verb: "Put the cover on the bench."

### STE-V-07 · Use CAN, MUST and WILL; do not use SHALL, SHOULD, MIGHT, WOULD or OUGHT
`severity: error` · `applies: all` · `check: lint UNAPPROVED_WORD`

| Meaning | STE |
|---|---|
| ability or possibility | CAN |
| necessity or obligation | MUST, or a direct command |
| result or future | WILL |

- ✗ The operator should wear gloves.
- ✓ Wear gloves.
- ✗ The seal might leak.
- ✓ The seal can leak.

MAY: confirm its status in your issue of the dictionary before you use it. When in doubt, use CAN for possibility, and write permission as a direct statement.
