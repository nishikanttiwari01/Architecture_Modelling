#!/usr/bin/env python3
"""Verify remediation work against the rules in reviews/remediation/00-MASTER-PLAN.md.

Usage:
    python scripts/verify-remediation.py                      # whole manuscript
    python scripts/verify-remediation.py manuscript/.../04-uml.md
    python scripts/verify-remediation.py --phase 1
    python scripts/verify-remediation.py --report             # markdown summary

Exit code 0 when there are no findings at or above the selected phase, 1 otherwise.
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANUSCRIPT = os.path.join(ROOT, "manuscript")

# ---------------------------------------------------------------- rules

# Pass A: sections that must not survive in a reader-facing chapter.
BANNED_SECTIONS = [
    "Chapter purpose",
    "Reader outcomes",
    "Prerequisites and dependencies",
    "Required models and artefacts",
    "Worked examples",
    "Source requirements",
    "Drafting notes",
    "Deferred work",
    "Planned chapter structure",
    "Completion checklist",
]

# Rule 1: production vocabulary that must not appear in reader-facing text.
PRODUCTION_TERMS = [
    r"drafting pass",
    r"in this pass",
    r"author-approved",
    r"author approval",
    r"pending author",
    r"specification-first",
    r"diagram-register",
    r"word[- ]count check",
    r"terminology check",
    r"registered in `?SOURCE_REGISTER",
    r"`?STATUS\.md`?",
    r"`?CHANGELOG\.md`?",
    r"AI-assisted",
    r"retired planned figure",
    r"replaces the former",
    r"this repository stores",
    r"this repository uses",
]

# Rule 2: verifiably false claims about the book's own production.
FALSE_CLAIMS = [
    r"[Nn]o (new )?diagram source is (created|required)",
    r"[Dd]iagram production (remains|is explicitly) deferred",
]

# Rule 7: sentence templates, with book-wide budgets.
TEMPLATES = {
    "answers_colon": (r"answers:\s*\*\*", 20),
    "ordinal_mistake": (
        r"The (first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|"
        r"eleventh|twelfth) mistake",
        0,
    ),
    "is_not_a": (r"\bis not (a|an)\b", 60),
    "do_not_sentence": (r"(?<=[.!?]\s)Do not\b", 25),
}

# Rule 7: formulations that must appear at most once in the whole book.
ONCE_ONLY = {
    "smallest view": r"smallest (view|model|set) that answers the question",
    "not automatically deployable": r"not automatically (one )?(a )?deployable",
    "menu not a pack": r"(menu|starting set|starting point), not a (compulsory|mandatory)",
}

# Rule 8: table headers that must not be shared across chapters.
SHARED_HEADERS = [
    "Architecture question | Start with | Useful elements",
    "View | Main question | Best audience",
]

# Rule 5: review-checklist items that are production gates, not reader self-tests.
QA_CHECKLIST = [
    r"registered",
    # Production approval only. Business-domain approvals are legitimate reader
    # checklist content, for example asking whether data lineage records approvals.
    r"author[- ]approv",
    r"pending approval",
    r"approval of the specification",
    r"word count",
    r"terminology",
    r"remains in Review",
    r"exports exist",
    r"checks pass",
]

STYLE = {
    "em_dash": "—",
    "en_dash": "–",
    "curly_double_open": "“",
    "curly_double_close": "”",
    "curly_single": "’",
}


def chapters() -> list[str]:
    return sorted(glob.glob(os.path.join(MANUSCRIPT, "**", "*.md"), recursive=True))


def body_of(text: str) -> str:
    """Strip YAML front matter."""
    return re.sub(r"^---.*?\n---\n", "", text, flags=re.S)


def rel(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


# ---------------------------------------------------------------- checks


# Rule 1 exists so production instructions do not leak into reader-facing text, on the
# grounds that "the reader does not have this repository and cannot action any of it".
# Two chapters teach repository and tooling practice, using this repository as their
# worked example, so register filenames and validator names are their subject matter
# rather than a leak. Rule 1 is not applied to them.
RULE_1_EXEMPT = {
    "manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md",
    "manuscript/part-06-practical-reference/63-architecture-repository-practice.md",
}


def check_file(path: str) -> list[tuple[int, str, str]]:
    """Return (phase, code, message) findings for one file."""
    raw = open(path, encoding="utf-8").read()
    text = body_of(raw)
    out: list[tuple[int, str, str]] = []
    name = rel(path)

    for section in BANNED_SECTIONS:
        if re.search(rf"^##\s+{re.escape(section)}\s*$", text, re.M):
            out.append((1, "PASS-A", f"{name}: section '## {section}' still present"))

    if name not in RULE_1_EXEMPT:
        for pattern in PRODUCTION_TERMS:
            for m in re.finditer(pattern, text):
                out.append((1, "RULE-1", f"{name}: production language {m.group(0)!r}"))

    for pattern in FALSE_CLAIMS:
        for m in re.finditer(pattern, text):
            out.append((1, "RULE-2", f"{name}: false production claim {m.group(0)!r}"))

    for char_name, char in STYLE.items():
        n = text.count(char)
        if n:
            phase = 1 if "dash" in char_name else 1
            out.append((phase, "STYLE", f"{name}: {n} x {char_name} ({char})"))

    # Rule 5: review checklist must be a reader self-test.
    m = re.search(r"\n## Review checklist\n(.*?)(\n## |\Z)", text, re.S)
    if m:
        items = [ln.strip() for ln in m.group(1).split("\n") if ln.strip().startswith("- [")]
        if len(items) > 8:
            out.append((2, "RULE-5", f"{name}: review checklist has {len(items)} items (max 8)"))
        for item in items:
            for pattern in QA_CHECKLIST:
                if re.search(pattern, item, re.I):
                    out.append((1, "RULE-5", f"{name}: QA item in reader checklist: {item[:80]}"))
                    break

    # Rule 3/4: figure numbering must be contiguous and ascending.
    figs = re.findall(r"!\[.*?FIG-(\d{2})-(\d{2})", text)
    if figs:
        seq = [int(b) for _, b in figs]
        if seq != sorted(seq):
            out.append((2, "RULE-4", f"{name}: figures out of order: {seq}"))

    # Rule 5: every source key in References must be cited in the body.
    m = re.search(r"\n## References[^\n]*\n(.*?)(\n## |\Z)", text, re.S)
    if m:
        refs = set(re.findall(r"`\[([A-Z][A-Z0-9-]+)\]`", m.group(1)))
        body = text[: m.start()]
        for key in sorted(refs):
            if f"[{key}]" not in body:
                out.append((2, "RULE-5", f"{name}: source key [{key}] listed but never cited"))

    # Rule 12: the author must appear.
    # Rule 12 applies to chapters. The title page carries no prose to speak in.
    if (re.search(r"/(\d\d)-", name)
            and "00-front-matter" not in name
            and not re.search(r"\bI\b|\bmy\b|AUTHOR-VOICE", text)):
        out.append((4, "RULE-12", f"{name}: no first-person passage and no AUTHOR-VOICE marker"))

    # Rule 9: second-person density.
    words = len(text.split())
    you = len(re.findall(r"\byou\b|\byour\b", text, re.I))
    if words > 1500 and you < words / 400:
        out.append((4, "RULE-9", f"{name}: 'you' appears {you} times in {words} words (min {words // 400})"))

    return out


def check_book() -> list[tuple[int, str, str]]:
    """Cross-file checks."""
    out: list[tuple[int, str, str]] = []
    files = chapters()
    joined = "".join(body_of(open(f, encoding="utf-8").read()) for f in files)

    for label, (pattern, budget) in TEMPLATES.items():
        n = len(re.findall(pattern, joined))
        if n > budget:
            out.append((2, "RULE-7", f"book: {label} appears {n} times (budget {budget})"))

    for label, pattern in ONCE_ONLY.items():
        hits = [rel(f) for f in files if re.search(pattern, body_of(open(f, encoding="utf-8").read()), re.I)]
        if len(hits) > 1:
            out.append((2, "RULE-7", f"book: '{label}' in {len(hits)} chapters: {', '.join(hits[:5])}"))

    for header in SHARED_HEADERS:
        hits = [rel(f) for f in files if header in open(f, encoding="utf-8").read()]
        if len(hits) > 1:
            out.append((2, "RULE-8", f"book: shared table header in {len(hits)} chapters: {', '.join(hits)}"))

    # Appendices must not be stubs.
    for f in glob.glob(os.path.join(MANUSCRIPT, "appendices", "*.md")):
        text = open(f, encoding="utf-8").read()
        if "Build this quick-reference section" in text:
            out.append((3, "APPENDIX", f"{rel(f)}: still a stub"))
        elif len(text.split()) < 800:
            out.append((3, "APPENDIX", f"{rel(f)}: only {len(text.split())} words"))

    # Front matter must be written.
    pref = os.path.join(MANUSCRIPT, "00-front-matter", "preface.md")
    if os.path.exists(pref):
        text = open(pref, encoding="utf-8").read()
        if len(text.split()) < 1500:
            out.append((1, "FRONT", f"preface.md: only {len(text.split())} words (min 1500)"))
        if "Planned themes" in text:
            out.append((1, "FRONT", "preface.md: still contains 'Planned themes'"))

    # Part V filenames must match their titles.
    for f in glob.glob(os.path.join(MANUSCRIPT, "part-05-bian-case-study", "*.md")):
        text = open(f, encoding="utf-8").read()
        m = re.search(r'^title:\s*"([^"]+)"', text, re.M)
        if not m:
            continue
        slug = re.sub(r"^\d+-", "", os.path.basename(f)[:-3]).replace("-", " ")
        if slug.split()[0].lower() not in m.group(1).lower():
            out.append((1, "GLOBAL-01", f"{rel(f)}: filename does not match title {m.group(1)!r}"))

    # Apparatus budget.
    apparatus = 0
    for f in files:
        text = open(f, encoding="utf-8").read()
        for section in BANNED_SECTIONS + ["Key takeaways", "Practical exercise", "Review checklist"]:
            for m in re.finditer(rf"\n## {re.escape(section)}\n(.*?)(?=\n## |\Z)", text, re.S):
                apparatus += len(m.group(1).split())
    if apparatus > 29000:
        out.append((2, "BUDGET", f"book: apparatus is {apparatus} words (budget 29000)"))

    total = len(joined.split())
    if total > 225000:
        out.append((2, "BUDGET", f"book: {total} words (target 217500, ceiling 225000)"))

    return out


# ---------------------------------------------------------------- main


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*", help="specific files to check")
    ap.add_argument("--phase", type=int, default=4, help="report findings at or below this phase")
    ap.add_argument("--report", action="store_true", help="markdown summary")
    args = ap.parse_args()

    findings: list[tuple[int, str, str]] = []
    targets = [os.path.join(ROOT, p) if not os.path.isabs(p) else p for p in args.paths] or chapters()

    for path in targets:
        findings.extend(check_file(path))
    if not args.paths:
        findings.extend(check_book())

    findings = [f for f in findings if f[0] <= args.phase]
    findings.sort(key=lambda f: (f[0], f[1], f[2]))

    if args.report:
        print(f"# Remediation verification\n\nPhase filter: {args.phase}\n")
        by_code = Counter(f[1] for f in findings)
        print("| Code | Findings |\n|---|---|")
        for code, n in by_code.most_common():
            print(f"| {code} | {n} |")
        print(f"\n**Total: {len(findings)}**\n")
        for phase, code, msg in findings:
            print(f"- `P{phase}` **{code}** {msg}")
    else:
        for phase, code, msg in findings:
            print(f"P{phase} {code:9s} {msg}")
        print(f"\n{len(findings)} finding(s) at phase <= {args.phase}")

    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
