import unittest

from hygiene import ledger_errors, valid_title


class Conventions(unittest.TestCase):
    def test_valid_titles(self):
        for title in (
            "CR-010 · Wordmark round 2, four surfboard I studies",
            "M0-004 · Read-only worker preflight with frozen checks",
            "OPS-001 · Repository hygiene and PR conventions",
            "CR-013-A-05 · White master",
        ):
            with self.subTest(title=title):
                self.assertTrue(valid_title(title))

    def test_invalid_titles(self):
        for title in (
            "M0: add read-only worker preflight with frozen checks",
            "Hurricane Party · Factory Zero restart and first playable minute",
            "CR-010 · Hurricane Party wordmark round 2 — four surfboard I studies",
            "CR-10 · Short", "M0-0012 · Long", "AB-010 · Other",
            "CR-010 · ", "CR-010 · lower case", "OPS-002 · Title: details",
            "CR-010 · Title CR-012", "CR-010 · First · Second", "M0-001 - Test",
            "CR-014 · A\nB", "CR-010-a · Lowercase suffix",
        ):
            with self.subTest(title=title):
                self.assertFalse(valid_title(title))

    def test_calendar_and_format(self):
        self.assertEqual(ledger_errors("# Decisions\n\n2028-02-29 · D001 · Leap day."), [])
        for stamp in ("2026-2-01", "2026-02-29", "2026-13-07", "12/13/2026",
                      "13 December 2026", "2026-12-13T04:00Z", "Unknown"):
            with self.subTest(stamp=stamp):
                self.assertEqual(ledger_errors(f"# Ledger\n\n{stamp} · D001 · Text"), [3])

    def test_multiple_rows(self):
        text = "2026-12-13 · D001 · OK\n2026/12/13 · D002 · Bad\n\n12-13-26 · D003 · Bad"
        self.assertEqual(ledger_errors(text), [2, 4])

    def test_appendix(self):
        text = ("## 12 December 2026 · What carries forward\n"
                "D005 and D006 above are historical.\n"
                "| Draft | Recorded direction |\n|---|---|\n| #4 · CR-000 | Pending |\n"
                "## 2026-12-13 · Notes\nSupporting prose.\n"
                "**[Town signs](art) · proposed comparison.**")
        self.assertEqual(ledger_errors(text), [1])
