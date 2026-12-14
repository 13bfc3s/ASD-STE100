# 09 - Writing practices

These practices make STE text consistent and clear. Some of them follow directly from the rules in sections 01 to 08.

### STE-WP-01 · Use one term for one item, and use it consistently
`severity: warn` · `applies: all` · `check: review`

Do not use different words for the same item, and do not use the same word for different items. Register each technical name in `project/dictionary.csv`. Use exactly that form.

- ✗ Remove the cover … Install the lid … Close the panel. (one item, three names)
- ✓ Remove the cover … Install the cover … Close the cover.

### STE-WP-02 · Be as specific as possible
`severity: warn` · `applies: all` · `check: review`

Give values, tolerances, locations and identifiers. Do not use vague words.

- ✗ Tighten the nut a little.
- ✓ Tighten the nut to a torque of 12 N·m.
- ✗ Wait some time.
- ✓ Wait 5 minutes.

### STE-WP-03 · Do not use slang, jargon, idioms, humor or contractions
`severity: error` · `applies: all` · `check: lint CONTRACTION; review`

- ✗ Don't over-torque the bolt.
- ✓ Do not tighten the bolt to more than the specified torque.
- ✗ Make sure the seal is good to go.
- ✓ Make sure that the seal is serviceable.

### STE-WP-04 · Make each pronoun refer clearly to one noun
`severity: advice` · `applies: all` · `check: lint PRONOUN_REF; review`

IT, THEY, THIS and THESE must refer to one noun that the reader can find without doubt. When there is doubt, repeat the noun.

- ✗ Remove the filter from the housing and clean it.
- ✓ Remove the filter from the housing. Clean the filter.

### STE-WP-05 · Write the full term at the first use of an abbreviation
`severity: warn` · `applies: all` · `check: review`

Write the full term, then the abbreviation in parentheses. After that, use only the abbreviation. Register it in `project/dictionary.csv`.

### STE-WP-06 · Use IF for a condition and WHEN for a time or an event
`severity: advice` · `applies: all` · `check: review`

- ✓ If the seal is damaged, replace it. (it can be damaged, or not)
- ✓ When the pressure is 0 kPa, disconnect the hose. (the pressure will become 0 kPa)

### STE-WP-07 · Do not use "and/or", "etc." or Latin abbreviations
`severity: error` · `applies: all` · `check: lint UNAPPROVED_WORD`

- ✗ Clean the filter and/or replace it.
- ✓ Clean the filter. If the filter is damaged, replace it.
- ✗ Remove the screws, washers, etc.
- ✓ Remove the screws, the washers and the spacers.
- ✗ Use a solvent, e.g. isopropyl alcohol.
- ✓ Use a solvent, for example isopropyl alcohol.
