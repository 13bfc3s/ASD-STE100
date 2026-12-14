#!/usr/bin/env python3
"""build.py - regenerate the indexes that are built from the spec, and check their sources.

Usage (run from anywhere):
    python _tools/build.py           # write _shared/rules.json and _shared/quick-reference.md
    python _tools/build.py --check   # exit 1 if either file is stale or a source is inconsistent

Sources (one home per fact):
    _shared/spec/*.md                 rules: "### STE-X-NN · title" + a metadata line
    _shared/lexicon/unapproved.csv    substitutions
    _tools/quick-reference.head.md    the fixed head of quick-reference.md

Consistency checks: rule IDs are unique and well formed; every `lint CHECK` named in a rule exists
in ste_lint.py; every rule named in ste_lint.py and in unapproved.csv exists in the spec.
Standard library only.
"""
import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = ROOT / "_shared" / "spec"
UNAPPROVED = ROOT / "_shared" / "lexicon" / "unapproved.csv"
HEAD = ROOT / "_tools" / "quick-reference.head.md"
RULES_OUT = ROOT / "_shared" / "rules.json"
QUICK_OUT = ROOT / "_shared" / "quick-reference.md"

RULE_RE = re.compile(r"^### (STE-[A-Z]+-\d{2}) · (.+?)\s*$")
META_RE = re.compile(r"^`severity: (error|warn|advice)` · `applies: ([a-z, ]+)` · `check: ([^`]+)`\s*$")
TITLE_RE = re.compile(r"^# (\d{2}) - (.+)$")

sys.path.insert(0, str(ROOT / "_tools"))
import ste_lint  # noqa: E402


def parse_spec():
    rules, problems, sections = [], [], []
    for path in sorted(SPEC.glob("[0-9][0-9]-*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        section, fence = None, False
        for i, line in enumerate(lines):
            if line.startswith("```"):
                fence = not fence
            if fence:
                continue
            t = TITLE_RE.match(line)
            if t and section is None:
                section = {"number": t.group(1), "title": t.group(2), "file": f"_shared/spec/{path.name}"}
                sections.append(section)
            m = RULE_RE.match(line)
            if not m:
                if line.startswith("### STE-"):
                    problems.append(f"{path.name}:{i + 1}: malformed rule heading")
                continue
            meta = META_RE.match(lines[i + 1]) if i + 1 < len(lines) else None
            if not meta:
                problems.append(f"{path.name}:{i + 2}: rule {m.group(1)} has no valid metadata line")
                continue
            check = meta.group(3).strip()
            lint_ids = re.findall(r"\b[A-Z][A-Z_]{3,}\b", check.split(";")[0]) if check.startswith("lint") else []
            rules.append({
                "id": m.group(1),
                "title": m.group(2),
                "severity": meta.group(1),
                "applies": [a.strip() for a in meta.group(2).split(",")],
                "check": check,
                "lint": lint_ids,
                "review": "review" in check,
                "section": section["title"] if section else "",
                "file": f"_shared/spec/{path.name}",
            })
    return rules, sections, problems


def read_unapproved():
    text = UNAPPROVED.read_text(encoding="utf-8")
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith("#")]
    return list(csv.DictReader(io.StringIO("\n".join(lines))))


def consistency(rules, rows):
    problems = []
    ids = [r["id"] for r in rules]
    for dup in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"duplicate rule id {dup}")
    known = set(ids)
    for r in rules:
        for c in r["lint"]:
            if c not in ste_lint.CHECKS:
                problems.append(f"{r['id']} names lint check {c}, which ste_lint.py does not have")
    for check, (rule, _) in ste_lint.CHECKS.items():
        for rid in rule.split("|"):
            if rid.startswith("STE-") and rid not in known:
                problems.append(f"ste_lint.py check {check} cites unknown rule {rid}")
    for row in rows:
        rid = (row.get("rule") or "").strip()
        if rid not in known:
            problems.append(f"unapproved.csv term '{row.get('term')}' cites unknown rule {rid}")
    return problems


def render_rules(rules, sections):
    return json.dumps({
        "generated_by": "_tools/build.py — do not edit by hand",
        "source": "_shared/spec/*.md",
        "note": "Rule IDs are this repository's own, not official ASD-STE100 rule numbers. See NOTICE.md.",
        "sections": sections,
        "rules": rules,
    }, indent=2, ensure_ascii=False) + "\n"


def render_quick(rules, sections, rows):
    out = [HEAD.read_text(encoding="utf-8").rstrip(), "", "## Rules", ""]
    by_section = {}
    for r in rules:
        by_section.setdefault(r["file"], []).append(r)
    for s in sections:
        items = by_section.get(s["file"], [])
        if not items:
            continue
        out.append(f"**{s['number']} {s['title']}** (`{s['file']}`)")
        out.append("")
        for r in items:
            out.append(f"- `{r['id']}` {r['title']} — *{r['severity']}*")
        out.append("")
    out += ["## Substitutions (unapproved → approved)", "",
            "Words in CAPITALS are the approved alternatives. `...` marks where the object goes.", ""]
    groups = {}
    for row in rows:
        groups.setdefault(row["rule"].strip(), []).append(row)
    labels = {r["id"]: r["title"] for r in rules}
    for rid in sorted(groups):
        out.append(f"**{rid}** {labels.get(rid, '')}")
        out.append("")
        out.append("; ".join(f"{row['term'].strip()} → {row['use_instead'].strip()}" for row in groups[rid]))
        out.append("")
    out += ["## Not in this file", "",
            "- Approved meanings and parts of speech: `_shared/lexicon/approved.csv` (working subset) or your official dictionary.",
            "- Technical names and verbs: `_shared/lexicon/technical-names.md`, `technical-verbs.md`, `_shared/project/dictionary.csv`.",
            "- Before/after patterns by symptom: `_shared/rewriting-playbook.md`.", ""]
    return "\n".join(out)


def main(argv):
    check = "--check" in argv
    rules, sections, problems = parse_spec()
    rows = read_unapproved()
    problems += consistency(rules, rows)
    rules_text = render_rules(rules, sections)
    quick_text = render_quick(rules, sections, rows)
    if check:
        for path, text in ((RULES_OUT, rules_text), (QUICK_OUT, quick_text)):
            if not path.is_file() or path.read_text(encoding="utf-8") != text:
                problems.append(f"{path.relative_to(ROOT)} is stale: run python _tools/build.py")
    else:
        RULES_OUT.write_text(rules_text, encoding="utf-8")
        QUICK_OUT.write_text(quick_text, encoding="utf-8")
    for p in problems:
        print("problem:", p)
    print(f"{len(rules)} rules in {len(sections)} sections, {len(rows)} substitutions"
          + ("" if check else f"; wrote {RULES_OUT.relative_to(ROOT)}, {QUICK_OUT.relative_to(ROOT)}"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
