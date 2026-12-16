"""Offline checks. Only synthetic files and a mock transport are used."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import build8
import publish


class Acceptance(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name)
        self.zip = self.folder / "playable.zip"
        with ZipFile(self.zip, "w") as z:
            z.writestr("Game.exe", "fixture")
        self.before = self.folder / "before.mp4"
        self.after = self.folder / "after.mp4"
        self.before.write_bytes(b"old fixture")
        self.after.write_bytes(b"new fixture")
        self.rev = "a" * 40
        self.review = self.folder / "playable.zip.build8.json"
        self.digest = publish.sha([self.zip])

    def start(self):
        build8.prepare(self.zip, "b" * 40, self.rev, "test rider", self.before, self.after)
        return json.loads(self.review.read_text(encoding="utf-8"))

    def complete(self):
        report = self.start()
        for item in report["checks"]:
            report["checks"][item] = True
        self.review.write_text(json.dumps(report), encoding="utf-8")
        return report

    def check(self):
        build8.check(self.zip, self.rev, self.digest)

    def test_missing_evidence_stops_before_network(self):
        with patch.object(publish, "gh", side_effect=AssertionError), self.assertRaises(ValueError):
            publish.publish(self.zip, "Game.exe", 8, self.rev)

    def test_new_template_is_unconfirmed_and_never_overwrites(self):
        self.assertTrue(all(v is False for v in self.start()["checks"].values()))
        with self.assertRaises(ValueError):
            self.check()
        with self.assertRaises(FileExistsError):
            self.start()

    def test_specific_package_and_source(self):
        self.complete()
        self.check()
        for revision, digest in [("c" * 40, self.digest), (self.rev, "0" * 64)]:
            with self.assertRaises(ValueError):
                build8.check(self.zip, revision, digest)
        with patch.object(build8, "inputs_digest", return_value="0" * 64), self.assertRaises(ValueError):
            self.check()

    def test_reject_stale_or_reused_captures(self):
        self.complete()
        for data in (b"", self.before.read_bytes(), b"changed"):
            self.after.write_bytes(data)
            with self.assertRaises(ValueError):
                self.check()
        self.before.unlink()
        with self.assertRaises(ValueError):
            self.check()

    def test_explicit_boolean_required_for_every_check(self):
        record = self.complete()
        for value in (None, False, 1, "yes"):
            record["checks"]["wardrobe"] = value
            self.review.write_text(json.dumps(record), encoding="utf-8")
            with self.assertRaises(ValueError):
                self.check()
        del record["checks"]["wardrobe"]
        self.review.write_text(json.dumps(record), encoding="utf-8")
        with self.assertRaises(ValueError):
            self.check()

    def test_no_duplicate_clip_or_same_revision(self):
        for rev, clip in [(self.rev, self.after), (self.rev[:8], self.after), ("b" * 40, self.before)]:
            with self.assertRaises(ValueError):
                build8.prepare(self.zip, rev, self.rev, "Rae", self.before, clip)
        self.assertFalse(self.review.exists())

    def test_comparison_files_inside_package_stop_before_network(self):
        for name, payload in (("folder/record.zip.build8.json", b"private"),
                              ("media/renamed.mov", self.before.read_bytes())):
            with self.subTest(name=name):
                with ZipFile(self.zip, "w") as archive:
                    archive.writestr("Game.exe", "fixture")
                    archive.writestr(name, payload)
                with self.assertRaisesRegex(ValueError, "outside"):
                    self.start()
                self.assertFalse(self.review.exists())

    def test_successful_review_private_files_stay_local(self):
        self.complete()
        with patch.object(publish, "check_destination") as destination, \
                patch.object(publish, "gh", side_effect=RuntimeError("draft")) as cli:
            with self.assertRaisesRegex(RuntimeError, "draft"):
                publish.publish(self.zip, "Game.exe", 8, self.rev)
            self.assertTrue(destination.called)
            args = cli.call_args.args
            self.assertEqual(args[:2], ("release", "create"))
            self.assertEqual(len(args[3:args.index("--repo")]), 2)
            self.assertTrue(args[3].endswith(".zip"))
            self.assertTrue(args[4].endswith("SHA256SUMS.txt"))
            for f in [self.review, self.before, self.after]:
                self.assertNotIn(f.name, str(args))
