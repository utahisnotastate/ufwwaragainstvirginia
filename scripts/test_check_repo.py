"""Tests for check_repo.py. Run with: python -m unittest discover -s scripts -p "test_*.py" -v"""

from __future__ import annotations

import unittest

import check_repo as cr

NOTE = """# Example: validation notes

## Corrections applied

- one
- two

## Open issues (suggested pull requests)

### 1. First

- **Severity:** blocking
- **Where:** somewhere

### 2. Second

- **Severity:** minor

## Verified

- not counted

## Not verified

- a
- b
- c
"""


class NoteCounts(unittest.TestCase):
    def test_counts_each_section_separately(self) -> None:
        self.assertEqual(cr.note_counts(NOTE), (2, 2, 1, 3))

    def test_missing_sections_count_as_zero(self) -> None:
        self.assertEqual(cr.note_counts("# Nothing here\n"), (0, 0, 0, 0))


class Registry(unittest.TestCase):
    def test_registry_has_56_jurisdictions(self) -> None:
        self.assertEqual(len(cr.ALL_JURISDICTIONS), 56)

    def test_documented_gaps_are_real_jurisdictions(self) -> None:
        self.assertLessEqual(cr.NO_LEGACY_DRAFT, cr.ALL_JURISDICTIONS)


class Links(unittest.TestCase):
    def test_link_pattern_skips_images_and_finds_targets(self) -> None:
        text = "See [a](a.md), ![img](x.png) and [b](../b.md#part)."
        self.assertEqual(cr.LINK.findall(text), ["a.md", "../b.md#part"])


class WholeRepository(unittest.TestCase):
    def test_the_repository_passes_its_own_checks(self) -> None:
        failures = cr.Failures()
        for check in cr.CHECKS:
            check(failures)
        self.assertEqual(failures, [])


if __name__ == "__main__":
    unittest.main()
