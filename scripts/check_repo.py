#!/usr/bin/env python3
"""Consistency checks for this repository.

Run from anywhere:   python scripts/check_repo.py
Exit status is 0 when every check passes and 1 otherwise. Standard library only.

These checks test that the repository agrees with itself: that the files the README and ISSUES.md
describe exist, that the counts they publish match the notes they summarise, that the fiscal analysis
shows the model's real output, and that relative links resolve. They do not test whether any legal
citation, fiscal input or policy claim is correct. That still needs a person and a primary source.
"""

from __future__ import annotations

import ast
import re
import subprocess
import sys
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parent.parent

# The 50 states, the District of Columbia and the five inhabited territories, as file-name slugs.
ALL_JURISDICTIONS = frozenset("""
alabama alaska american-samoa arizona arkansas california colorado connecticut delaware
district-of-columbia florida georgia guam hawaii idaho illinois indiana iowa kansas kentucky
louisiana maine maryland massachusetts michigan minnesota mississippi missouri montana nebraska
nevada new-hampshire new-jersey new-mexico new-york north-carolina north-dakota
northern-mariana-islands ohio oklahoma oregon pennsylvania puerto-rico rhode-island south-carolina
south-dakota tennessee texas u-s-virgin-islands utah vermont virginia washington west-virginia
wisconsin wyoming
""".split())

# Jurisdictions with no legacy draft, on purpose. README.md ("Coverage") and CONTRIBUTING.md explain why:
# the roadmap needs a funding analysis per state before any text is written, not a template copy.
NO_LEGACY_DRAFT = frozenset({"connecticut", "kansas"})

STATUS_BANNER = "> **Status: unofficial public draft.**"
LEGACY_NOTICE = "> **Legacy package.**"
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)")
FENCE = re.compile(r"^```.*?^```", re.M | re.S)


class Failures(list):
    def add(self, check: str, message: str) -> None:
        self.append(f"{check}: {message}")


def slugs(folder: str) -> set[str]:
    return {p.stem for p in (ROOT / folder).glob("*.md")}


def check_coverage(f: Failures) -> None:
    """legislation/ and issues/ cover the same jurisdictions, and only the documented ones are missing."""
    assert len(ALL_JURISDICTIONS) == 56
    expected = ALL_JURISDICTIONS - NO_LEGACY_DRAFT
    for folder in ("legislation", "issues"):
        found = slugs(folder)
        for s in sorted(expected - found):
            f.add("coverage", f"{folder}/{s}.md is missing")
        for s in sorted(found - ALL_JURISDICTIONS):
            f.add("coverage", f"{folder}/{s}.md is not a known jurisdiction slug")
        for s in sorted(found & NO_LEGACY_DRAFT):
            f.add("coverage", f"{folder}/{s}.md now exists: update NO_LEGACY_DRAFT, README.md and CONTRIBUTING.md")
    readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
    claim = f"{len(expected)} of {len(ALL_JURISDICTIONS)} jurisdictions"
    if claim not in readme:
        f.add("coverage", f'README.md does not say "{claim}"')


def check_banners(f: Failures) -> None:
    """CONTRIBUTING.md: keep the status banner at the top of every legislation file."""
    for path in sorted((ROOT / "legislation").glob("*.md")):
        head = path.read_text(encoding="utf-8").splitlines()[:10]
        if not any(line.startswith(STATUS_BANNER) for line in head):
            f.add("banner", f"{path.relative_to(ROOT)} has no status banner in its first 10 lines")
        if not any(line.startswith(LEGACY_NOTICE) for line in head):
            f.add("banner", f"{path.relative_to(ROOT)} has no legacy-package notice in its first 10 lines")


def _section(text: str, heading: str) -> str:
    for part in re.split(r"^## ", text, flags=re.M):
        if part.startswith(heading):
            return part
    return ""


def note_counts(text: str) -> tuple[int, int, int, int]:
    """Corrections applied, open issues, blocking open issues, not verified, as ISSUES.md counts them."""
    corrections = len(re.findall(r"^- ", _section(text, "Corrections applied"), re.M))
    open_part = _section(text, "Open issues")
    open_issues = len(re.findall(r"^### ", open_part, re.M))
    blocking = len(re.findall(r"\*\*Severity:\*\*\s*blocking", open_part))
    not_verified = len(re.findall(r"^- ", _section(text, "Not verified"), re.M))
    return corrections, open_issues, blocking, not_verified


def check_issue_index(f: Failures) -> None:
    """The index table in ISSUES.md lists every jurisdiction once and its counts match issues/<slug>.md."""
    text = (ROOT / "ISSUES.md").read_text(encoding="utf-8")
    try:
        index = text.split("<!-- INDEX:START -->", 1)[1].split("<!-- INDEX:END -->", 1)[0]
    except IndexError:
        f.add("index", "ISSUES.md has no INDEX:START / INDEX:END block")
        return
    seen: list[str] = []
    totals = [0, 0, 0, 0]
    for row in index.splitlines():
        if "[notes](" not in row:
            continue
        cells = [c.strip() for c in row.strip().strip("|").split("|")]
        m = re.search(r"issues/([\w-]+)\.md", cells[2])
        if not m or len(cells) < 7:
            f.add("index", f"cannot parse row: {row}")
            continue
        slug = m.group(1)
        seen.append(slug)
        published = tuple(int(c) for c in cells[3:7])
        totals = [a + b for a, b in zip(totals, published)]
        note = ROOT / "issues" / f"{slug}.md"
        if note.exists():
            actual = note_counts(note.read_text(encoding="utf-8"))
            if actual != published:
                f.add("index", f"{slug}: ISSUES.md says {published}, issues/{slug}.md has {actual} "
                               "(corrections, open, blocking, not verified)")
    for s in sorted(set(seen) ^ slugs("issues")):
        f.add("index", f"{s} is in only one of ISSUES.md's index and issues/")
    for s in sorted({s for s in seen if seen.count(s) > 1}):
        f.add("index", f"{s} appears more than once in the ISSUES.md index")
    m = re.search(r"(\d+) corrections applied, (\d+) open issues \((\d+) blocking\), (\d+) items", index)
    if not m:
        f.add("index", "ISSUES.md index has no totals sentence")
    elif [int(x) for x in m.groups()] != totals:
        f.add("index", f"ISSUES.md totals sentence says {list(map(int, m.groups()))}, rows add up to {totals}")
    readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
    c, o, b, n = totals
    if f"applied {c} corrections and left {o} open issues ({b} of them blocking) and {n} items" not in readme:
        f.add("index", f"README.md's validation-pass figures do not match ISSUES.md totals {totals}")


def check_fiscal_tables(f: Failures) -> None:
    """fiscal-model.md promises that its "Model output" section is the unedited output of fiscal_model.py."""
    folder = ROOT / "virginia-dividend"
    doc = (folder / "fiscal-model.md").read_text(encoding="utf-8")
    try:
        published = doc.split("\n# Model output\n", 1)[1].split("\n## What the model shows", 1)[0]
    except IndexError:
        f.add("fiscal", "fiscal-model.md has no '# Model output' ... '## What the model shows' section")
        return
    run = subprocess.run([sys.executable, "fiscal_model.py"], cwd=folder, capture_output=True, text=True)
    if run.returncode != 0:
        f.add("fiscal", f"fiscal_model.py failed: {run.stderr.strip()[-500:]}")
        return
    want = run.stdout.strip().splitlines()
    got = published.replace("\\$", "$").strip().splitlines()
    if want != got:
        for i, (a, b) in enumerate(zip(want + [""] * len(got), got + [""] * len(want))):
            if a != b:
                f.add("fiscal", f"fiscal-model.md differs from fiscal_model.py output at line {i + 1} of the "
                                f"section: doc has {b!r}, model prints {a!r}. Re-run the model and paste its output")
                break


def test_names(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    return [n.name for c in tree.body if isinstance(c, ast.ClassDef)
            for n in c.body if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")]


def check_test_claims(f: Failures) -> None:
    """Documents that quote the number of tests, or name tests, match test_fiscal_model.py."""
    folder = ROOT / "virginia-dividend"
    names = test_names(folder / "test_fiscal_model.py")
    count = len(names)
    claim = re.compile(r"\b(\d+) (?:checks|tests)\b")
    for doc in ("README.md", "virginia-dividend/README.md", "virginia-dividend/fiscal-model.md",
                "virginia-dividend/design-notes.md"):
        for m in claim.finditer(" ".join((ROOT / doc).read_text(encoding="utf-8").split())):
            if int(m.group(1)) != count:
                f.add("tests", f'{doc} says "{m.group(0)}" but test_fiscal_model.py has {count}')
    rule_check = (folder / "rule-check.md").read_text(encoding="utf-8")
    for name in sorted(set(re.findall(r"`(test_\w+)`", rule_check)) - set(names)):
        f.add("tests", f"rule-check.md names {name}, which is not in test_fiscal_model.py")


def check_links(f: Failures) -> None:
    """Every relative Markdown link points at a file or folder that exists."""
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = FENCE.sub("", path.read_text(encoding="utf-8"))
        for target in LINK.findall(text):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith("#"):
                continue
            file_part = target.split("#", 1)[0]
            if file_part and not (path.parent / file_part).exists():
                f.add("links", f"{path.relative_to(ROOT)} links to {target}, which does not exist")


CHECKS: tuple[Callable[[Failures], None], ...] = (
    check_coverage, check_banners, check_issue_index, check_fiscal_tables, check_test_claims, check_links,
)


def main() -> int:
    failures = Failures()
    for check in CHECKS:
        before = len(failures)
        check(failures)
        status = "ok" if len(failures) == before else f"{len(failures) - before} problem(s)"
        print(f"{check.__name__.removeprefix('check_'):<14} {status}")
    for line in failures:
        print(f"  - {line}")
    print(f"\n{'All checks passed.' if not failures else f'{len(failures)} problem(s) found.'}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
