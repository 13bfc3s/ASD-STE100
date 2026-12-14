#!/usr/bin/env python3
"""ste_lint.py - heuristic checker for ASD-STE100 Simplified Technical English (STE).

Usage (run from the workspace root):
    python _tools/ste_lint.py FILE [FILE ...]
    python _tools/ste_lint.py - < text.md            # read stdin
    python _tools/ste_lint.py --explain STE-P-01      # print one rule

Options:
    --mode auto|procedure|description   text type for unlabeled prose (default auto)
    --strict-vocab       also report words that are in no lexicon (UNKNOWN_WORD)
    --fail-on error|warn fail on errors only (default) or on warnings too
    --json               print JSON instead of text
    --check-file PATH    write an ICM check file: first line `pass` or `fail: <why>`
    --lexicon DIR        lexicon folder (default _shared/lexicon)
    --dictionary CSV     project dictionary (default _shared/project/dictionary.csv)

Input is plain text or Markdown. Headings, tables, code blocks and front matter are skipped.
Numbered list items are procedure steps. Lines that start with WARNING:, CAUTION:, DANGER:
or NOTE: are notices. Exit code: 0 pass, 1 fail, 2 usage error.

The script finds what a pattern can find. It cannot judge approved meanings, parts of speech,
one topic per sentence or technical accuracy: stage 03_review does that. Standard library only.
"""
import argparse
import csv
import io
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LEXICON = ROOT / "_shared" / "lexicon"
DEFAULT_DICTIONARY = ROOT / "_shared" / "project" / "dictionary.csv"
RULES_JSON = ROOT / "_shared" / "rules.json"

# check id -> (rule id, default severity). build.py makes sure every `lint X` in spec/ is here.
CHECKS = {
    "SENTENCE_LENGTH": ("STE-P-01|STE-D-01", "error"),
    "PARAGRAPH_LENGTH": ("STE-D-03", "error"),
    "SEMICOLON": ("STE-PU-01", "error"),
    "CONTRACTION": ("STE-WP-03", "error"),
    "PERFECT_TENSE": ("STE-V-02", "error"),
    "PROGRESSIVE": ("STE-V-01", "error"),
    "ING_FORM": ("STE-V-03", "warn"),
    "PASSIVE": ("STE-V-04", "warn"),
    "NOMINALIZATION": ("STE-V-05", "warn"),
    "UNAPPROVED_WORD": ("(from lexicon)", "error"),
    "UNKNOWN_WORD": ("STE-W-01", "warn"),
    "NOUN_CLUSTER": ("STE-NC-01", "warn"),
    "LIST_CANDIDATE": ("STE-S-03", "advice"),
    "MULTI_INSTRUCTION": ("STE-P-02", "warn"),
    "IMPERATIVE": ("STE-P-03", "warn"),
    "CONDITION_COMMA": ("STE-P-04", "warn"),
    "NOTE_INSTRUCTION": ("STE-P-05", "warn"),
    "SAFETY_COMMAND": ("STE-SI-02", "warn"),
    "SAFETY_RISK": ("STE-SI-03", "warn"),
    "PARENTHESES": ("STE-PU-03", "warn"),
    "PRONOUN_REF": ("STE-WP-04", "advice"),
}

LIMITS = {"procedure": 20, "safety": 20, "description": 25, "note": 25}
SEVERITY_ORDER = {"error": 0, "warn": 1, "advice": 2}

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:[-'’./·][A-Za-z0-9]+)*")
NOTICE_RE = re.compile(r"^(?:[-*+]\s+)?\**(WARNING|CAUTION|DANGER|NOTE)\**\s*:\s*\**\s*(.*)$", re.I)
ALERT_RE = re.compile(r"^\[!(WARNING|CAUTION|DANGER|NOTE|IMPORTANT|TIP)\]\s*(.*)$", re.I)
LIST_RE = re.compile(r"^(\d+[.)]|[a-z][.)]|\(\w{1,3}\)|[-*+])\s+(.*)$")
CONDITION_WORDS = {"if", "when", "before", "after", "while", "until", "unless"}
DETERMINERS = {"the", "a", "an", "all", "each", "this", "these", "that", "those", "your", "its",
               "their", "it", "them", "both", "any", "one", "two", "three", "four"}
BE_FORMS = {"am", "is", "are", "was", "were", "be", "been", "being"}
ABBREVIATIONS = {"e.g", "i.e", "etc", "fig", "no", "vs", "approx", "ref", "para", "min", "max",
                 "qty", "dia", "approx", "ca", "cf", "nr", "pp", "vol", "rev", "std"}
IRREGULAR_PP = {"been", "done", "made", "put", "set", "cut", "held", "kept", "found", "given",
                "gone", "shown", "seen", "let", "read", "written", "broken", "bent", "fallen",
                "become", "told", "got", "gotten", "worn", "taken", "known", "built", "sent",
                "left", "run", "begun", "brought", "bought", "thrown", "drawn", "driven",
                "frozen", "hidden", "laid", "led", "lost", "paid", "said", "sold", "shut",
                "spun", "split", "spread", "struck", "stuck", "torn", "won", "wound"}
ING_ALLOW = {"during", "nothing", "something", "anything", "everything", "ceiling", "ceilings",
             "morning", "evening", "housing", "housings", "bearing", "bearings", "fitting",
             "fittings", "coupling", "couplings", "bushing", "bushings", "tubing", "wiring",
             "lining", "linings", "opening", "openings", "building", "buildings"}
EXTRA_FUNCTION = {"not", "no", "than", "that", "which", "who", "whose", "what", "its", "their",
                  "our", "his", "her", "my", "to", "per", "every", "some", "less", "least", "very",
                  "here", "do", "does", "did", "could", "may", "shall", "should", "would", "might",
                  "will", "must", "can", "cannot"} | BE_FORMS
EXTRA_IMPERATIVES = {"do", "make", "refer", "wait", "let", "put", "set", "get", "go", "keep",
                     "see", "use", "click", "select", "enter", "type", "press", "record", "write"}
TN_MARK = "zztnzz"
NOT_PP = {"speed", "need", "feed", "seed", "bleed", "red", "bed", "shed", "hundred", "weed", "reed"}
NOT_IMPERATIVE = {"am", "is", "are", "was", "were", "been", "be", "can", "could", "must", "will", "has",
                  "had", "have", "does", "did", "done"}
PREP_SKIP = {"in", "into", "of", "from", "at", "per", "no", "on"}


# ---------------------------------------------------------------- lexicon

def read_csv(path):
    if not path or not Path(path).is_file():
        return []
    text = Path(path).read_text(encoding="utf-8")
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    return list(csv.DictReader(io.StringIO("\n".join(lines))))


def verb_forms(word):
    forms = {word}
    if re.search(r"(s|sh|ch|x|z|o)$", word):
        forms.add(word + "es")
    elif re.search(r"[^aeiou]y$", word):
        forms.add(word[:-1] + "ies")
    else:
        forms.add(word + "s")
    if word.endswith("e"):
        forms.add(word + "d")
    elif re.search(r"[^aeiou]y$", word):
        forms.add(word[:-1] + "ied")
    else:
        forms.add(word + "ed")
        if re.search(r"[^aeiou][aeiou][bdgmnprt]$", word) and len(word) <= 4:
            forms.add(word + word[-1] + "ed")
    return forms


def noun_forms(word):
    if re.search(r"(s|sh|ch|x|z)$", word):
        return {word, word + "es"}
    if re.search(r"[^aeiou]y$", word):
        return {word, word[:-1] + "ies"}
    return {word, word + "s"}


def ing_forms(word):
    stem = word[:-1] if word.endswith("e") and not word.endswith("ee") else word
    out = {stem + "ing"}
    if re.search(r"[^aeiou][aeiou][bdgmnprt]$", word) and len(word) <= 4:
        out.add(word + word[-1] + "ing")
    return out


class Lexicon:
    def __init__(self, lexicon_dir, dictionary):
        lexicon_dir = Path(lexicon_dir)
        official = lexicon_dir / "official"
        self.source = "working"
        approved_path = lexicon_dir / "approved.csv"
        unapproved_path = lexicon_dir / "unapproved.csv"
        if (official / "approved.csv").is_file():
            approved_path, self.source = official / "approved.csv", "official"
        if (official / "unapproved.csv").is_file():
            unapproved_path = official / "unapproved.csv"
        self.approved_rows = read_csv(approved_path)
        self.unapproved_rows = read_csv(unapproved_path)
        self.dictionary_rows = read_csv(dictionary)

        self.known = set()          # every approved form
        self.pos = {}               # form -> set of pos
        for row in self.approved_rows:
            word = (row.get("word") or "").strip().lower()
            pos = (row.get("pos") or "").strip().lower()
            if not word:
                continue
            forms = {word}
            listed = [f.strip().lower() for f in (row.get("forms") or "").split("|") if f.strip()]
            if listed:
                forms |= set(listed)
            elif pos == "v":
                forms |= verb_forms(word)
            elif pos == "n":
                forms |= noun_forms(word)
            for f in forms:
                self.known.add(f)
                self.pos.setdefault(f, set()).add(pos)

        self.function = {w for w, p in self.pos.items() if p & {"art", "prep", "conj", "pron", "adv", "num"}}
        self.function |= EXTRA_FUNCTION
        self.adjectives = {w for w, p in self.pos.items() if "adj" in p}
        self.verb_only = {w for w, p in self.pos.items() if p == {"v"}}

        self.terms = []             # (regex, row) for TN and TV phrases, longest first
        self.tv = set()
        for row in self.dictionary_rows:
            for key in ("term", "short_form"):
                term = (row.get(key) or "").strip()
                if not term:
                    continue
                words = term.lower().split()
                if (row.get("kind") or "").strip().upper() == "TV" and len(words) == 1:
                    self.tv |= verb_forms(words[0])
                    continue
                parts = [re.escape(w) for w in words]
                parts[-1] = parts[-1] + r"(?:s|es)?"
                self.terms.append((len(words), re.compile(r"(?<![\w-])" + r"\s+".join(parts) + r"(?![\w-])", re.I)))
        self.terms.sort(key=lambda t: -t[0])

        bases = {(r.get("word") or "").strip().lower() for r in self.approved_rows
                 if (r.get("pos") or "").strip().lower() == "v"}
        self.imperatives = (bases | self.tv | EXTRA_IMPERATIVES) - NOT_IMPERATIVE

        self.unapproved = []        # (regex, row, is_verb)
        for row in self.unapproved_rows:
            term = (row.get("term") or "").strip().lower()
            if not term:
                continue
            pos = (row.get("pos") or "").strip().lower()
            words = term.split()
            first = words[0]
            if pos in ("v", "phrasal v") and re.fullmatch(r"[a-z]+", first):
                variants = verb_forms(first) | ing_forms(first)
                if first == "carry":
                    variants |= {"carries", "carried"}
                head = "(?:" + "|".join(sorted(map(re.escape, variants), key=len, reverse=True)) + ")"
            else:
                head = re.escape(first)
            rest = [re.escape(w) for w in words[1:]]
            if pos == "phrasal v" and len(words) == 2 and words[1] in {"off", "on", "out", "up", "back", "in", "over", "down"}:
                # verb + particle, or verb + short object + particle at the end of a clause
                pattern = head + r"(?:\s+" + rest[0] + r"\b|(?:\s+[\w-]+){1,3}\s+" + rest[0] + r"(?=\s*[.,;:!?)]|\s*$))"
            else:
                pattern = head + "".join(r"\s+" + w for w in rest)
            if pos in ("n", "adj", "adv", "prep", "conj", "v") and len(words) == 1:
                if pos == "n":
                    pattern = "(?:" + "|".join(map(re.escape, noun_forms(first))) + ")"
            regex = re.compile(r"(?<![\w-])" + pattern + r"(?![\w-])", re.I)
            self.unapproved.append((regex, row, pos == "v" and len(words) == 1, pos == "phrasal v"))
        self.unapproved_words = {(r.get("term") or "").strip().lower() for r in self.unapproved_rows}
        self.unapproved_verbs = {(r.get("term") or "").strip().lower().split()[0] for r in self.unapproved_rows
                                 if (r.get("pos") or "").strip().lower() in ("v", "phrasal v")
                                 and (r.get("term") or "").strip()}

    def mask(self, text):
        """Replace each word of a registered TN or TV phrase with a marker, keeping word count."""
        for _, regex in self.terms:
            text = regex.sub(lambda m: " ".join(TN_MARK for _ in m.group(0).split()), text)
        return text


# ---------------------------------------------------------------- parsing

class Block:
    def __init__(self, kind, line, label=None, item=None):
        self.kind = kind            # procedure | description | safety | note | None (decide later)
        self.label = label
        self.item = item            # list marker, or None for prose
        self.text = ""
        self.segments = []          # (offset, line)
        self.line = line

    def add(self, text, line):
        if self.text:
            self.text += " "
        self.segments.append((len(self.text), line))
        self.text += text

    def line_at(self, offset):
        line = self.line
        for start, ln in self.segments:
            if start <= offset:
                line = ln
        return line


def parse(text):
    lines = text.splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                start = i + 1
                break
    blocks, current, fence = [], None, False
    for i in range(start, len(lines)):
        lineno, raw = i + 1, lines[i]
        s = raw.strip()
        if s.startswith("```") or s.startswith("~~~"):
            fence = not fence
            current = None
            continue
        if fence or not s or s.startswith("#") or s.startswith("|") or s.startswith("<!--"):
            current = None
            continue
        if s.startswith(">"):
            s = s.lstrip(">").strip()
            if not s:
                continue
            m = ALERT_RE.match(s)
            if m:
                label = m.group(1).upper()
                label = "NOTE" if label in ("IMPORTANT", "TIP") else label
                current = Block("note" if label == "NOTE" else "safety", lineno, label=label)
                blocks.append(current)
                if m.group(2).strip():
                    current.add(m.group(2).strip(), lineno)
                continue
        m = NOTICE_RE.match(s)
        if m:
            label = m.group(1).upper()
            kind = "note" if label == "NOTE" else "safety"
            current = Block(kind, lineno, label=label)
            blocks.append(current)
            if m.group(2).strip():
                current.add(m.group(2).strip(), lineno)
            continue
        m = LIST_RE.match(s)
        if m:
            marker = m.group(1)
            numbered = bool(re.match(r"\d", marker)) or bool(re.match(r"[a-z][.)]$", marker))
            current = Block("procedure" if numbered else None, lineno, item=marker)
            blocks.append(current)
            current.add(m.group(2).strip(), lineno)
            continue
        if current is None:
            current = Block(None, lineno)
            blocks.append(current)
        current.add(s, lineno)
    return [b for b in blocks if b.text.strip()]


def split_sentences(text):
    """Return (offset, sentence) pairs."""
    out, begin = [], 0
    for m in re.finditer(r"[.!?](?=[\s\"')\]]|$)", text):
        end = m.end()
        before = re.search(r"(\S+)\.$", text[begin:end])
        if before:
            word = before.group(1).lower().lstrip("(\"'").rstrip(".")
            if word in ABBREVIATIONS or (len(word) == 1 and word.isalpha()):
                continue
        sentence = text[begin:end].strip()
        if sentence:
            out.append((begin + (len(text[begin:end]) - len(text[begin:end].lstrip())), sentence))
        begin = end
    tail = text[begin:].strip()
    if tail:
        out.append((begin + (len(text[begin:]) - len(text[begin:].lstrip())), tail))
    return out


def words(text):
    return WORD_RE.findall(text)


# ---------------------------------------------------------------- checks

class Linter:
    def __init__(self, lexicon, mode="auto", strict_vocab=False, rules=None):
        self.lex = lexicon
        self.mode = mode
        self.strict = strict_vocab
        self.rules = rules or {}

    def severity_for(self, rule, default):
        r = self.rules.get(rule)
        return r["severity"] if r else default

    def is_imperative(self, sentence):
        toks = [t.lower() for t in words(sentence)]
        if not toks:
            return False
        if toks[0] in CONDITION_WORDS:
            if "," not in sentence:
                return False
            toks = [t.lower() for t in words(sentence.split(",", 1)[1])]
            if not toks:
                return False
        first = toks[0]
        if first in self.lex.imperatives or first in self.lex.unapproved_verbs or first == TN_MARK:
            return first != TN_MARK or len(toks) > 1 and toks[1] in DETERMINERS
        unknown = first not in self.lex.known and first not in self.lex.function
        return unknown and len(toks) > 1 and toks[1] in DETERMINERS

    def lint(self, text, path="-"):
        findings = []
        blocks = parse(text)

        def add(check, rule, severity, line, message, excerpt):
            findings.append({"file": path, "line": line, "check": check, "rule": rule,
                             "severity": severity, "message": message, "excerpt": excerpt[:160]})

        for block in blocks:
            sentences = split_sentences(block.text)
            kinds = []
            for idx, (offset, sentence) in enumerate(sentences):
                masked = self.lex.mask(sentence)
                kind = block.kind
                if kind is None:
                    if self.mode != "auto":
                        kind = self.mode
                    else:
                        kind = "procedure" if self.is_imperative(masked) else "description"
                if block.kind == "procedure" and idx > 0 and not self.is_imperative(masked):
                    kind = "description"
                kinds.append(kind)
                line = block.line_at(offset)
                self.check_sentence(add, sentence, masked, kind, line, block, idx)

            if block.kind is None and block.item is None and len(sentences) > 6 and all(k == "description" for k in kinds):
                add("PARAGRAPH_LENGTH", "STE-D-03", "error", block.line,
                    f"Paragraph has {len(sentences)} sentences (max 6). Divide it by topic.", block.text)
            if block.kind == "safety":
                first = self.lex.mask(sentences[0][1]) if sentences else ""
                if first and not (self.is_imperative(first) or first.lower().startswith("do not")):
                    add("SAFETY_COMMAND", "STE-SI-02", "warn", block.line,
                        f"{block.label} does not start with a command. Start with a verb or DO NOT.", first)
                if len(sentences) < 2:
                    add("SAFETY_RISK", "STE-SI-03", "warn", block.line,
                        f"{block.label} gives no explanation of the risk. Add a short sentence that says what can occur.",
                        block.text)
            if block.kind == "note":
                for offset, sentence in sentences:
                    masked = self.lex.mask(sentence)
                    if self.is_imperative(masked) or re.search(r"\b(must|do not)\b", sentence, re.I):
                        add("NOTE_INSTRUCTION", "STE-P-05", "warn", block.line_at(offset),
                            "Note gives an instruction. Move the instruction to a step; keep only information in the note.",
                            sentence)
            if block.kind == "procedure" and sentences:
                first = self.lex.mask(sentences[0][1])
                if not self.is_imperative(first):
                    add("IMPERATIVE", "STE-P-03", "warn", block.line,
                        "Step does not start with a command (or a condition and a command).", sentences[0][1])
        findings.sort(key=lambda f: (f["file"], f["line"], SEVERITY_ORDER[f["severity"]]))
        return findings

    def check_sentence(self, add, sentence, masked, kind, line, block, idx):
        toks = words(sentence)
        limit = LIMITS[kind]
        if len(toks) > limit:
            rule = "STE-P-01" if kind in ("procedure", "safety") else "STE-D-01"
            add("SENTENCE_LENGTH", rule, "error", line,
                f"{kind.capitalize()} sentence has {len(toks)} words (max {limit}).", sentence)

        if ";" in sentence:
            add("SEMICOLON", "STE-PU-01", "error", line, "Semicolon. Write two sentences or a list.", sentence)

        m = re.search(r"\b\w+(?:n['’]t|['’](?:re|ll|ve|d|m))\b|\b(?:it|that|there|what|let)['’]s\b", sentence, re.I)
        if m:
            add("CONTRACTION", "STE-WP-03", "error", line, f"Contraction \"{m.group(0)}\". Write the full words.", sentence)

        low = masked.lower()
        pp = r"(?:\w{2,}ed|" + "|".join(sorted(IRREGULAR_PP)) + r")"
        for m in re.finditer(r"\b(has|have|had|having)\s+(?:not\s+|\w+ly\s+)?(" + pp + r")\b", low):
            if m.group(2) in NOT_PP:
                continue
            add("PERFECT_TENSE", "STE-V-02", "error", line,
                f"\"{m.group(0)}\" is a perfect tense. Use the simple past, or the participle as an adjective with BE.", sentence)

        progressive_words = set()
        for m in re.finditer(r"\b(am|is|are|was|were|be|been)\s+(?:not\s+|\w+ly\s+)?(\w{3,}ing)\b", low):
            word = m.group(2)
            if word in ING_ALLOW or TN_MARK in word:
                continue
            progressive_words.add(word)
            add("PROGRESSIVE", "STE-V-01", "error", line,
                f"\"{m.group(0)}\" is a progressive tense. Use the simple present.", sentence)

        for tok in words(masked):
            t = tok.lower()
            last = t.split("-")[-1]
            if last.endswith("ing") and last not in ING_ALLOW and t not in progressive_words and TN_MARK not in t:
                stem = last[:-3]
                if len(stem) >= 3 and re.search(r"[aeiouy]", stem):
                    add("ING_FORM", "STE-V-03", "warn", line,
                        f"\"{tok}\" is an -ing form. Rewrite with a clause (\"before you install\"), "
                        "or register it in the project dictionary if it is part of a technical name.", sentence)

        for m in re.finditer(r"\b(am|is|are|was|were|be|been|being)\s+(?:not\s+|\w+ly\s+)?(" + pp + r")\s+by\b", low):
            add("PASSIVE", "STE-V-04", "warn", line,
                f"Passive voice with an agent (\"{m.group(0)}\"). Make the agent the subject.", sentence)
        if kind == "description" and not re.search(r"\s+by\b", low):
            m = re.search(r"\b(am|is|are|was|were|be|been)\s+(?:not\s+|\w+ly\s+)?(" + pp + r")\b", low)
            if m and m.group(2) not in self.lex.adjectives and m.group(2) not in NOT_PP:
                add("PASSIVE", "STE-V-04", "advice", line,
                    f"Possible passive (\"{m.group(0)}\"). Keep it only if it gives a condition, or the doer is not important.",
                    sentence)

        m = re.search(r"\b(make|makes|made|do|does|did|perform\w*|conduct\w*|carr(?:y|ies|ied) out|give|gives|gave)\s+"
                      r"(?:an?|the)\s+(\w+(?:tion|sion|ment|ance|ence))\b", low)
        if m:
            add("NOMINALIZATION", "STE-V-05", "warn", line,
                f"Action hidden in a noun (\"{m.group(0)}\"). Use the verb.", sentence)

        for regex, row, is_verb, is_phrasal in self.lex.unapproved:
            for m in regex.finditer(masked):
                if is_verb:
                    prev = re.findall(r"[\w']+", masked[:m.start()].lower())
                    if prev and (prev[-1] in DETERMINERS or prev[-1] in BE_FORMS or prev[-1] in PREP_SKIP):
                        continue   # a noun or adjective use of the same spelling
                if is_phrasal:
                    particle = m.group(0).split()[-1]
                    if particle.isupper() or re.search(r"\b(to|in|at|on|into)\s+\S+$", m.group(0), re.I):
                        continue   # "Set the switch to ON": a preposition and displayed text
                rule = (row.get("rule") or "STE-W-01").strip()
                alt = (row.get("use_instead") or "").strip()
                add("UNAPPROVED_WORD", rule, self.severity_for(rule, "error"), line,
                    f"\"{m.group(0)}\" is not approved ({row.get('pos', '').strip()}). Use: {alt}.", sentence)

        if self.strict:
            reported = set()
            for tok in words(masked):
                t = tok.lower()
                if (t in reported or TN_MARK in t or t in self.lex.known or t in self.lex.function
                        or t in self.lex.tv or any(c.isdigit() for c in t) or (tok.isupper() and len(tok) > 1)
                        or t in self.lex.unapproved_words or t.endswith("ing") or len(t) < 2
                        or "·" in t or "/" in t or re.fullmatch(r"[a-zµ°]{0,2}[A-Z][A-Za-z]*", tok) and not tok.istitle()):
                    continue
                reported.add(t)
                add("UNKNOWN_WORD", "STE-W-01", "warn", line,
                    f"\"{tok}\" is in no lexicon. Use an approved word, or register it as a TN or TV.", sentence)

        for segment in re.split(r"[,;:()\"“”]", masked):
            seg = words(segment)
            run, best = [], []
            for i, tok in enumerate(seg):
                t = tok.lower()
                first_verb = i == 0 and t in self.lex.imperatives
                noun_like = (not first_verb and t not in self.lex.function and t not in self.lex.verb_only
                             and t not in self.lex.adjectives and t not in self.lex.tv
                             and not any(c.isdigit() for c in t) and not t.endswith("ly")
                             and t not in self.lex.unapproved_words and len(t) > 1)
                if noun_like:
                    run.append(tok)
                    if len(run) > len(best):
                        best = list(run)
                else:
                    run = []
            if len(best) >= 4:
                shown = " ".join("[TN]" if TN_MARK in w else w for w in best)
                add("NOUN_CLUSTER", "STE-NC-01", "warn", line,
                    f"Possible noun cluster of {len(best)} words (\"{shown}\"). Max 3: use prepositions or a short name.",
                    sentence)

        if sentence.count(",") >= 3 and re.search(r"\b(and|or)\b", sentence):
            add("LIST_CANDIDATE", "STE-S-03", "advice", line,
                "Three or more items in one sentence. Consider a vertical list.", sentence)

        if kind in ("procedure", "safety"):
            for m in re.finditer(r"\b(?:and|then)\s+(\w+)\s+(?:the|a|an|all|each|it|them|this|these|its)\b", low):
                if m.group(1) in self.lex.imperatives and m.group(1) not in self.lex.function:
                    add("MULTI_INSTRUCTION", "STE-P-02", "warn", line,
                        f"Two instructions? (\"{m.group(0)}\"). Write one instruction a step, unless the actions occur at the same time.",
                        sentence)
                    break

        lt = [w.lower() for w in words(masked)]
        if lt and lt[0] in CONDITION_WORDS and "," not in sentence:
            for i in range(2, len(lt) - 1):
                if lt[i] in self.lex.imperatives and lt[i + 1] in DETERMINERS and lt[i - 1] not in BE_FORMS:
                    add("CONDITION_COMMA", "STE-P-04", "warn", line,
                        "Condition first, then a comma, then the instruction.", sentence)
                    break

        for m in re.finditer(r"\(([^)]*)\)", sentence):
            if len(words(m.group(1))) >= 4:
                add("PARENTHESES", "STE-PU-03", "warn", line,
                    "Explanation in parentheses. Write it as a sentence.", sentence)

        if re.match(r"^(It|This|These|They)\s+(is|are|was|were|can|will|must|has|have|shows|causes|makes|gives)\b", sentence):
            add("PRONOUN_REF", "STE-WP-04", "advice", line,
                "Sentence starts with a pronoun. Make sure that it refers clearly to one noun, or repeat the noun.", sentence)


# ---------------------------------------------------------------- output

def load_rules():
    if RULES_JSON.is_file():
        data = json.loads(RULES_JSON.read_text(encoding="utf-8"))
        return {r["id"]: r for r in data.get("rules", [])}
    return {}


def summarize(findings):
    counts = {"error": 0, "warn": 0, "advice": 0}
    for f in findings:
        counts[f["severity"]] += 1
    return counts


def verdict(counts, fail_on):
    failing = counts["error"] + (counts["warn"] if fail_on == "warn" else 0)
    if failing == 0:
        return "pass"
    parts = [f"{counts['error']} error(s)"]
    if fail_on == "warn":
        parts.append(f"{counts['warn']} warning(s)")
    return "fail: " + ", ".join(parts)


def format_text(findings):
    out = []
    for f in findings:
        out.append(f"{f['file']}:{f['line']}: {f['severity']} [{f['check']}] {f['rule']}: {f['message']}")
        out.append(f"    | {f['excerpt']}")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Heuristic ASD-STE100 checker.")
    ap.add_argument("files", nargs="*")
    ap.add_argument("--mode", choices=["auto", "procedure", "description"], default="auto")
    ap.add_argument("--strict-vocab", action="store_true")
    ap.add_argument("--fail-on", choices=["error", "warn"], default="error")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check-file")
    ap.add_argument("--lexicon", default=str(DEFAULT_LEXICON))
    ap.add_argument("--dictionary", default=str(DEFAULT_DICTIONARY))
    ap.add_argument("--explain", metavar="RULE_ID")
    args = ap.parse_args(argv)

    rules = load_rules()
    if args.explain:
        rule = rules.get(args.explain.upper())
        if not rule:
            print(f"Unknown rule {args.explain}. Run python _tools/build.py if rules.json is missing.")
            return 2
        print(f"{rule['id']} · {rule['title']}\nseverity: {rule['severity']}  applies: {', '.join(rule['applies'])}  "
              f"check: {rule['check']}\ndetail: {rule['file']}")
        return 0
    if not args.files:
        ap.print_usage()
        return 2

    lexicon = Lexicon(args.lexicon, args.dictionary)
    linter = Linter(lexicon, mode=args.mode, strict_vocab=args.strict_vocab, rules=rules)
    findings = []
    for name in args.files:
        if name == "-":
            text = sys.stdin.read()
        else:
            p = Path(name)
            if not p.is_file():
                print(f"No such file: {name}", file=sys.stderr)
                return 2
            text = p.read_text(encoding="utf-8")
        findings += linter.lint(text, name)

    counts = summarize(findings)
    result = verdict(counts, args.fail_on)
    summary = {"verdict": result, "counts": counts, "lexicon": lexicon.source,
               "files": args.files, "mode": args.mode, "fail_on": args.fail_on}
    if args.json:
        print(json.dumps({"summary": summary, "findings": findings}, indent=2, ensure_ascii=False))
    else:
        if findings:
            print(format_text(findings))
        print(f"\n{result} — {counts['error']} error, {counts['warn']} warn, {counts['advice']} advice "
              f"(lexicon: {lexicon.source})")
    if args.check_file:
        body = f"{result}\n\nste_lint.py, lexicon: {lexicon.source}, fail-on: {args.fail_on}\n\n"
        body += (format_text(findings) + "\n") if findings else "No findings.\n"
        Path(args.check_file).write_text(body, encoding="utf-8")
    return 0 if result == "pass" else 1


if __name__ == "__main__":
    sys.exit(main())
