# Setup questionnaire - configure the factory once for a project

Ask these once for each project or product. Write the answers to `_shared/project/`. Every run reads them; no run asks them again.

1. **Product and readers.** What product do the texts describe, and who reads them (training, native language)? → `_shared/project/style.md`, first lines.
2. **Dictionary.** Do you have the official ASD-STE100 specification, and which issue? If yes, export its dictionary to `_shared/lexicon/official/` (see `_shared/lexicon/CONTEXT.md`). → `style.md`, "Dictionary issue".
3. **Contract rules.** Does a contract or standard (for example, S1000D, ATA iSpec 2200, ANSI Z535, ISO 20607) add rules: notice labels, spelling, exceptions to STE? → `style.md`, "Notice labels", "Spelling", "Exceptions".
4. **Terms.** Which part names, tools, materials, software terms and process verbs does the product use? Give an existing parts list, glossary or UI string list if one exists. → `_shared/project/dictionary.csv` (copy the header from `_templates/project-dictionary.csv`; delete the example rows).
5. **Output.** In which format does the finished text leave the workspace (Markdown, DITA, S1000D XML, Word), and who approves it? → `style.md`, "Output format"; the approver is the check of stage 03.

When the answers are written, start a run at [stages/01_brief](../stages/01_brief/CONTEXT.md).
