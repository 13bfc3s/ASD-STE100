# rewriting-playbook - from the symptom to the STE fix

Find the symptom (often a linter check ID), apply the move, and confirm the result with the rule. Each "after" is STE.

| # | Symptom | Check | Move | Before | After |
|---|---|---|---|---|---|
| 1 | Long procedural sentence | `SENTENCE_LENGTH` | One instruction a step. Move the purpose or the reason to a note. | Disconnect the connector from the sensor and put a cap on it to prevent contamination of the pins. | 1. Disconnect the connector from the sensor. 2. Put a cap on the connector. NOTE: The cap prevents contamination of the pins. |
| 2 | Long descriptive sentence | `SENTENCE_LENGTH` | Divide at each "which", "and", "so that". Repeat the noun. | The valve, which is spring-loaded, opens when the pressure increases above 300 kPa. | The valve is spring-loaded. It opens when the pressure is more than 300 kPa. |
| 3 | Unapproved word | `UNAPPROVED_WORD` | Use the alternative from the message. Adjust the grammar. | Ensure the cap is secured. | Make sure that the cap is attached. |
| 4 | Unknown word | `UNKNOWN_WORD` | Find an approved word. If it names a part, tool, material or process, register it as a TN or TV. | Remove the doohickey. | Remove the retaining clip. (TN, category 2) |
| 5 | -ing as a verb or noun | `ING_FORM` | Use a clause with YOU, or a noun with an approved verb. | Before installing the cover, … / Cleaning the filter prevents … | Before you install the cover, … / A clean filter prevents … |
| 6 | Perfect tense | `PERFECT_TENSE` | Use the simple past, or BE + the participle as an adjective. | After you have removed the cover, … | After you remove the cover, … / When the cover is removed, … |
| 7 | Progressive tense | `PROGRESSIVE` | Use the simple present. | While the engine is running, … | When the engine operates, … |
| 8 | Passive instruction | `PASSIVE`, `IMPERATIVE` | Use the imperative. | The filter must be replaced. | Replace the filter. |
| 9 | Passive description with an agent | `PASSIVE` | Make the agent the subject. | The pressure is controlled by the regulator. | The regulator controls the pressure. |
| 10 | Action as a noun | `NOMINALIZATION` | Use the verb. | Perform an adjustment of the linkage. | Adjust the linkage. |
| 11 | Phrasal verb | `UNAPPROVED_WORD` (`STE-V-06`) | One approved verb, or SET … TO for switches. | Turn off the pump. Carry out the test. | Stop the pump. Do the test. |
| 12 | Modal verb | `UNAPPROVED_WORD` (`STE-V-07`) | A command, MUST, CAN or WILL. | You should wear gloves. The hose might leak. | Wear gloves. The hose can leak. |
| 13 | TN as a verb | review (`STE-W-06`) | An approved verb + the TN as a noun. | Grease the bearing. Torque the nut. | Apply grease to the bearing. Tighten the nut to 12 N·m. |
| 14 | Noun cluster > 3 | `NOUN_CLUSTER` | Prepositions; or a short name after first use; or a hyphen. | the hydraulic system pressure relief valve | the relief valve of the hydraulic system |
| 15 | Two instructions | `MULTI_INSTRUCTION` | Two steps, unless the actions are at the same time. | Remove the bolts and discard the washers. | 1. Remove the bolts. 2. Discard the washers. |
| 16 | Condition after the command | `CONDITION_COMMA` | Condition first, then a comma. | Replace the seal if it is damaged. | If the seal is damaged, replace it. |
| 17 | Instruction in a note | `NOTE_INSTRUCTION` | Move it to a step. Keep the information. | NOTE: Do not reuse the gasket. | 5. Discard the gasket. NOTE: The gasket is a one-time-use part. |
| 18 | Warning without a command or a risk | `SAFETY_COMMAND`, `SAFETY_RISK` | Command first, then the specific risk. | WARNING: Hot surfaces. | WARNING: Do not touch the exhaust pipe until it is cool. The pipe can cause burns. |
| 19 | Semicolon | `SEMICOLON` | Two sentences. | Open the valve; the pressure decreases. | Open the valve. The pressure decreases. |
| 20 | Contraction | `CONTRACTION` | Full words. | Don't use solvent. | Do not use solvent. |
| 21 | Explanation in parentheses | `PARENTHESES` | A separate sentence. | Remove the cover (it is heavy). | Get help to remove the cover. The cover is heavy. |
| 22 | Telegraphic style | review (`STE-S-02`) | Add the articles, THAT and the verb. | Check valve closed. | Make sure that the valve is closed. |
| 23 | Vague pronoun | `PRONOUN_REF` | Repeat the noun. | Remove the filter from the housing and clean it. | Remove the filter from the housing. Clean the filter. |
| 24 | Vague quantity | review (`STE-WP-02`) | A value with a unit and, if necessary, a tolerance. | Tighten the nut firmly. | Tighten the nut to 12 N·m. |
| 25 | Many items in one sentence | `LIST_CANDIDATE` | A vertical list after a colon. | Make sure that the area is clean, dry, ventilated and free of tools. | Make sure that the area is: clean / dry / ventilated / clear of tools. (as a list) |

## When STE cannot keep the meaning

1. Do not drop the information.
2. Write the closest STE text.
3. Mark it `<!-- STE-FLAG: reason -->` for the review stage.
4. If a term is the reason, propose it as a TN or TV in the brief.
