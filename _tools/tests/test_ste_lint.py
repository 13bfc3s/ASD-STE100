"""Tests for ste_lint.py and build.py. Run: python -m unittest discover -s _tools/tests -v"""
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))

import build  # noqa: E402
import ste_lint  # noqa: E402

DICTIONARY = """term,kind,category,short_form,note
landing gear,TN,2,,
check valve,TN,2,,
ream,TV,1,,
"""


def lint(text, mode="auto", strict=False, dictionary=DICTIONARY):
    with tempfile.TemporaryDirectory() as d:
        dict_path = Path(d) / "dictionary.csv"
        dict_path.write_text(dictionary, encoding="utf-8")
        lex = ste_lint.Lexicon(ste_lint.DEFAULT_LEXICON, dict_path)
    linter = ste_lint.Linter(lex, mode=mode, strict_vocab=strict, rules=ste_lint.load_rules())
    return linter.lint(text, "t.md")


def checks(text, **kw):
    return {f["check"] for f in lint(text, **kw)}


class Compliant(unittest.TestCase):
    def test_compliant_procedure_has_no_errors_or_warnings(self):
        text = (
            "WARNING: Disconnect the electrical power before you start. High voltage can kill you.\n\n"
            "1. Remove the four bolts from the cover.\n"
            "2. If the seal is damaged, replace it.\n"
            "3. Set the PUMP switch to ON.\n"
            "4. Make sure that the valve is closed.\n\n"
            "NOTE: The seal is a one-time-use part.\n"
        )
        found = [f for f in lint(text) if f["severity"] != "advice"]
        self.assertEqual(found, [])

    def test_registered_technical_names_are_masked(self):
        self.assertNotIn("ING_FORM", checks("Examine the landing gear."))
        self.assertNotIn("UNAPPROVED_WORD", checks("Examine the check valve."))

    def test_o_ring_and_during_are_not_ing_forms(self):
        self.assertNotIn("ING_FORM", checks("Install the O-ring during the procedure."))


class Length(unittest.TestCase):
    def test_procedure_limit_is_20(self):
        ok = "Remove " + "the bolt " * 9 + "now."          # 20 words
        long = "Remove " + "the bolt " * 10 + "now."       # 22 words
        self.assertNotIn("SENTENCE_LENGTH", checks("1. " + ok))
        self.assertIn("SENTENCE_LENGTH", checks("1. " + long))

    def test_description_limit_is_25(self):
        ok = "The pump " + "has a part " * 7 + "inside."   # 24 words
        long = "The pump " + "has a part " * 8 + "inside."  # 27 words
        self.assertNotIn("SENTENCE_LENGTH", checks(ok))
        self.assertIn("SENTENCE_LENGTH", checks(long))

    def test_paragraph_limit_is_6(self):
        para = " ".join(["The pump has a part."] * 7)
        self.assertIn("PARAGRAPH_LENGTH", checks(para))
        self.assertNotIn("PARAGRAPH_LENGTH", checks(" ".join(["The pump has a part."] * 6)))

    def test_unit_symbol_does_not_join_sentences(self):
        text = "CAUTION: Do not tighten the plug to more than 25 N·m. This can cause damage to the threads."
        self.assertNotIn("SAFETY_RISK", checks(text))


class Vocabulary(unittest.TestCase):
    def test_unapproved_word_gives_alternative(self):
        found = [f for f in lint("Ensure that the valve is closed.") if f["check"] == "UNAPPROVED_WORD"]
        self.assertTrue(found)
        self.assertIn("MAKE SURE", found[0]["message"])

    def test_verb_spelling_used_as_noun_is_not_flagged(self):
        self.assertNotIn("UNAPPROVED_WORD", checks("Do a test. Record the check results in the log."))
        self.assertIn("UNAPPROVED_WORD", checks("Check the hose."))

    def test_phrasal_verbs(self):
        self.assertIn("UNAPPROVED_WORD", checks("Carry out the test."))
        self.assertIn("UNAPPROVED_WORD", checks("Turn the pump off."))
        self.assertNotIn("UNAPPROVED_WORD", checks("Set the switch to ON."))
        self.assertNotIn("UNAPPROVED_WORD", checks("Turn the selector to ON."))

    def test_modal_verbs(self):
        found = [f for f in lint("You should close the valve.") if f["check"] == "UNAPPROVED_WORD"]
        self.assertEqual(found[0]["rule"], "STE-V-07")

    def test_british_spelling_is_a_warning(self):
        found = [f for f in lint("Remove the aluminium cover.") if f["check"] == "UNAPPROVED_WORD"]
        self.assertEqual(found[0]["severity"], "warn")

    def test_strict_vocab_reports_unknown_words(self):
        self.assertIn("UNKNOWN_WORD", checks("Remove the doohickey.", strict=True))
        self.assertNotIn("UNKNOWN_WORD", checks("Remove the doohickey."))

    def test_unit_symbols_are_not_unknown(self):
        found = [f for f in lint("Make sure that the value is 25 kPa.", strict=True) if "kPa" in f["message"]]
        self.assertEqual(found, [])


class Verbs(unittest.TestCase):
    def test_perfect_tense(self):
        self.assertIn("PERFECT_TENSE", checks("The technician has removed the cover."))
        self.assertNotIn("PERFECT_TENSE", checks("The motor has speed control."))

    def test_progressive_tense(self):
        self.assertIn("PROGRESSIVE", checks("The pump is operating."))

    def test_ing_form(self):
        self.assertIn("ING_FORM", checks("Before installing the panel, clean the surface."))

    def test_passive_with_agent(self):
        self.assertIn("PASSIVE", checks("The pressure is controlled by the regulator."))

    def test_nominalization(self):
        self.assertIn("NOMINALIZATION", checks("Make an adjustment to the linkage."))


class Structure(unittest.TestCase):
    def test_noun_cluster(self):
        self.assertIn("NOUN_CLUSTER", checks("Examine the engine oil pressure indicator light."))
        self.assertNotIn("NOUN_CLUSTER", checks("Examine the indicator light for the engine oil pressure."))

    def test_multi_instruction(self):
        self.assertIn("MULTI_INSTRUCTION", checks("1. Remove the bolts and discard the washers."))

    def test_condition_comma(self):
        self.assertIn("CONDITION_COMMA", checks("1. If the seal is damaged replace it."))
        self.assertNotIn("CONDITION_COMMA", checks("1. If the seal is damaged, replace it."))

    def test_imperative(self):
        self.assertIn("IMPERATIVE", checks("1. The filter must be replaced."))

    def test_note_with_instruction(self):
        self.assertIn("NOTE_INSTRUCTION", checks("NOTE: Discard the O-ring."))
        self.assertNotIn("NOTE_INSTRUCTION", checks("NOTE: The O-ring is a one-time-use part."))

    def test_github_alert_is_a_notice(self):
        self.assertIn("SAFETY_RISK", checks("> [!WARNING]\n> Wear gloves."))

    def test_safety_structure(self):
        found = checks("CAUTION: High temperature.")
        self.assertIn("SAFETY_COMMAND", found)
        self.assertIn("SAFETY_RISK", found)

    def test_punctuation_and_contractions(self):
        self.assertIn("SEMICOLON", checks("Remove the cover; discard the gasket."))
        self.assertIn("CONTRACTION", checks("Don't touch the pipe."))
        self.assertIn("PARENTHESES", checks("Remove the cover (which is heavy, so get help)."))

    def test_code_and_tables_are_skipped(self):
        text = "```\nEnsure; don't\n```\n\n| Ensure | don't |\n|---|---|\n"
        self.assertEqual(lint(text), [])


class Examples(unittest.TestCase):
    def test_worked_examples_have_no_errors_or_warnings(self):
        import re
        text = (TOOLS.parent / "_shared" / "examples.md").read_text(encoding="utf-8")
        blocks = re.findall(r"### STE\n\n(.*?)\n### What changed", text, re.S)
        self.assertEqual(len(blocks), 3)
        rows = ["term,kind,category,short_form,note"]
        for line in re.findall(r"^Project dictionary entries: (.+)$", text, re.M):
            for group in line.rstrip(".").split(";"):
                m = re.match(r"\s*(.+?) \(TN (\d+)\)", group)
                rows += [f"{term.strip()},TN,{m.group(2)},," for term in m.group(1).split(",")]
        dictionary = "\n".join(rows) + "\n"
        for block in blocks:
            found = [f for f in lint(block, strict=True, dictionary=dictionary) if f["severity"] != "advice"]
            self.assertEqual(found, [], block)


class Cli(unittest.TestCase):
    def test_check_file_first_line(self):
        with tempfile.TemporaryDirectory() as d:
            src = Path(d) / "a.md"
            out = Path(d) / "check.md"
            src.write_text("1. Ensure that the valve is closed.\n", encoding="utf-8")
            code = ste_lint.main([str(src), "--check-file", str(out)])
            self.assertEqual(code, 1)
            self.assertTrue(out.read_text(encoding="utf-8").startswith("fail: 1 error(s)"))
            src.write_text("1. Make sure that the valve is closed.\n", encoding="utf-8")
            self.assertEqual(ste_lint.main([str(src), "--check-file", str(out)]), 0)
            self.assertEqual(out.read_text(encoding="utf-8").splitlines()[0], "pass")


class Build(unittest.TestCase):
    def test_generated_files_are_current_and_consistent(self):
        self.assertEqual(build.main(["--check"]), 0)

    def test_every_rule_has_metadata(self):
        rules, _, problems = build.parse_spec()
        self.assertEqual(problems, [])
        self.assertGreaterEqual(len(rules), 40)


if __name__ == "__main__":
    unittest.main()
