"""Exercise Git's real merge and the same check that runs on a PR checkout."""

import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class ParallelRecords(unittest.TestCase):
    def test_two_independent_drafts_and_a_legacy_edit(self):
        check = Path(__file__).with_name("hygiene.py").resolve()
        with tempfile.TemporaryDirectory() as work:
            def git(*args):
                return subprocess.check_output(
                    ["git", "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                     "-c", "commit.gpgsign=false", *args], cwd=work, text=True
                ).strip()

            def run_check():
                return subprocess.run(
                    [sys.executable, str(check)], cwd=work, capture_output=True, text=True,
                    env={**os.environ, "PR_BASE_SHA": "HEAD^1", "PR_TITLE": "CR-015 · Title"}
                )

            git("init", "-q", "-b", "main")
            history = Path(work, "DECISIONS.md")
            history.write_text("# Decisions\n", encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "Base")
            for key in ("CR-014", "CR-015"):
                git("switch", "-qc", key, "main")
                path = Path(work, "Records", key, "README.md")
                path.parent.mkdir(parents=True)
                path.write_text(f"2026-12-13 · {key} · Evidence.\n", encoding="utf-8")
                git("add", ".")
                git("commit", "-qm", key)

            git("switch", "-q", "CR-014")
            git("merge", "--no-ff", "-qm", "Test merge", "CR-015")
            result = run_check()
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            history.write_text("2026-12-13 · CR-015 · Shared edit.\n", encoding="utf-8")
            git("add", ".")
            git("commit", "--amend", "--no-edit", "-q")
            result = run_check()
            self.assertEqual(result.returncode, 1)
            self.assertIn("Historical ledger DECISIONS.md", result.stdout)
