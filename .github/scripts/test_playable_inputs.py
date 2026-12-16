"""Run Build 8 reference and offline publisher checks in the PR conventions job."""
from pathlib import Path
import json
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "Distribution"))
import build8
import test_build8 as acceptance
import test_publish


def load_tests(loader, tests, pattern):
    tests.addTests(loader.loadTestsFromModule(acceptance))
    tests.addTests(loader.loadTestsFromModule(test_publish))
    return tests


class PinnedDirection(unittest.TestCase):
    def test_reference_hashes(self):
        self.assertRegex(build8.inputs_digest(), r"^[a-f0-9]{64}$")

    def test_role_sources(self):
        sources = {
            "feedback": ("Build 7", "PLAYTEST-FEEDBACK-BUILD-7-2026-12-16.md"),
            "handoff": ("OPS-007", "Design/Build8/README.md"),
            "canon": ("OPS-007", "Design/HURRICANE-PARTY-Canon.md"),
            "motion": ("CR-017", "Design/Build7/Animation/Blender-Prompt.txt"),
            "study": ("CR-017", "Design/Build7/Animation/Riding-Study.md"),
            "wardrobe": ("CR-016", "Art/Concept/build-07/palmetto-05.png"),
            "suit_and_glasses": ("CR-015-A", "Art/Concept/build-07/rider-front.png"),
            "cast_first": ("CR-015", "Art/Concept/build-07/first-stories.png"),
            "cast_local": ("CR-015", "Art/Concept/build-07/local-stories.png"),
            "cast_shop": ("CR-015", "Art/Concept/build-07/shop-and-rival.png"),
            "biscuit": ("CR-003", "Art/Concept/characters/05-biscuit.png"),
            "wordmark": ("CR-014", "Art/Brand/White/HP-White-transparent.png"),
            "icon": ("CR-014", "Art/Concept/icons/B3.png"),
        }
        inputs = json.loads(build8.MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual({k: (v["record"], v["path"]) for k, v in inputs.items()}, sources)
        for role, (record, path) in sources.items():
            if path.endswith(".png"):
                # The progression decision reuses the original CR-015 sheet.
                ledger = "CR-015" if record == "CR-015-A" else record
                lines = (ROOT / "Records" / ledger / "assets.md").read_text(encoding="utf-8").splitlines()
                row = next(
                    line for line in lines if line.startswith("|") and f"(../../{path})" in line.split("|")[1])
                # CR-003 recorded prompts and paths before per-file hashes were introduced.
                if ledger != "CR-003":
                    self.assertIn(inputs[role]["sha256"], row, role)

    def test_entry_points(self):
        for filename in ("README.md", "AGENTS.md", "Design/HURRICANE-PARTY-Canon.md"):
            self.assertIn("Build8/README.md", (ROOT / filename).read_text(encoding="utf-8"))

    def test_current_costume_and_motion(self):
        guide = (ROOT / "Design/Build8/README.md").read_text(encoding="utf-8")
        for target in ("palmetto-05.png", "Blender-Prompt.txt", "Riding-Study.md",
                       "Build 7", "Biscuit", "CR-016", "CR-017", "only selectable rider",
                       "PLAYTEST-FEEDBACK-BUILD-7-2026-12-16.md"):
            self.assertIn(target, guide)
        for retired in ("rider-chase.png", "12-riders.png", "powder-blue"):
            self.assertNotIn(retired, guide)
