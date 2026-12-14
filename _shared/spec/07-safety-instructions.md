# 07 - Safety instructions

A safety instruction tells the reader how to prevent injury or damage. It must be clear at once, because the reader can be in danger. It obeys the procedure rules (`STE-P-*`), including the 20-word limit.

## Types

| Type | Use when | Example of the risk |
|---|---|---|
| WARNING | there is a risk of injury or death to persons | electrical shock, toxic fumes, moving parts |
| CAUTION | there is a risk of damage to equipment, materials or the environment | contamination, overtemperature, incorrect torque |

Your project can use more levels (for example, DANGER) if its standard requires them (for example, S1000D or ANSI Z535). Record them in `project/style.md`.

## Structure

1. Label: WARNING or CAUTION.
2. A clear and simple command: what to do or not do.
3. A short explanation of the risk: what can occur if the reader does not obey.

### STE-SI-01 · Use the correct type of safety instruction
`severity: error` · `applies: safety` · `check: review`

Use WARNING for a risk to persons. Use CAUTION for a risk to equipment. When both apply, use WARNING.

### STE-SI-02 · Start a safety instruction with a clear and simple command
`severity: error` · `applies: safety` · `check: lint SAFETY_COMMAND; review`

Start with an imperative verb or with DO NOT.

- ✗ WARNING: High voltage is present in the unit.
- ✓ WARNING: Disconnect the electrical power before you open the unit. High voltage can kill you.
- ✗ CAUTION: Damage to the seal can occur if a sharp tool is used.
- ✓ CAUTION: Do not use a sharp tool to remove the seal. A sharp tool can cause damage to the seal.

### STE-SI-03 · Give a short explanation of the risk
`severity: error` · `applies: safety` · `check: lint SAFETY_RISK; review`

After the command, tell the reader the specific risk. Be specific: "can cause burns", not "can be dangerous".

- ✗ WARNING: Wear gloves.
- ✓ WARNING: Wear gloves. The hydraulic fluid can cause skin irritation.

### STE-SI-04 · Put a safety instruction immediately before the step it applies to, never in a note
`severity: warn` · `applies: safety` · `check: review`

- A safety instruction that applies to the full procedure goes before step 1.
- A safety instruction that applies to one step goes immediately before that step.
- A note never contains a safety risk (`STE-P-05`).
