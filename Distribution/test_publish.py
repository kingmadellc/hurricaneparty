import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import publish


class Checks(unittest.TestCase):
    def setUp(self):
        quiet = patch("builtins.print")
        quiet.start()
        self.addCleanup(quiet.stop)
        d = tempfile.TemporaryDirectory()
        self.addCleanup(d.cleanup)
        self.file = Path(d.name) / "build.zip"
        with ZipFile(self.file, "w") as z:
            z.writestr("Win64/Game.exe", "test placeholder")
            z.writestr("Win64/Data/file", b"mock data")
        self.remote = {"full_name": publish.REPO, "private": True, "visibility": "private"}
        self.calls = []
        self.files = {}
        self.damaged = False

    def cli(self, *args):
        self.calls.append(args)
        if args[0] == "api":
            return json.dumps(self.remote)
        if args[1] == "create":
            for name in args[3:args.index("--repo")]:
                p = Path(name)
                self.files[p.name] = p.read_bytes()
        elif args[1] == "download":
            folder = Path(args[args.index("--dir")+1])
            for n, data in self.files.items():
                (folder / n).write_bytes(b"broken" if self.damaged else data)
        elif args[1] != "edit":
            self.fail(args)
        return ""

    def send(self):
        with patch.object(publish, "gh", self.cli):
            publish.publish(self.file, "Win64/Game.exe", 6, "a1234567")

    def test_success_and_digest(self):
        self.send()
        self.assertEqual(self.calls[-1][1], "edit")
        self.assertIn("--draft=false", self.calls[-1])
        self.assertIn(hashlib.sha256(self.file.read_bytes()).hexdigest(),
                      self.files["SHA256SUMS.txt"].decode())

    def test_reject_public_or_renamed(self):
        for change in ({"visibility":"public"}, {"full_name":"other/builds"}, {"private":False}):
            with patch.dict(self.remote, change), self.assertRaises(ValueError):
                self.send()
        self.assertFalse(self.files)

    def test_corrupt_download_stays_draft(self):
        self.damaged = True
        with self.assertRaises(ValueError):
            self.send()
        self.assertFalse(any(args[1]=="edit" for args in self.calls))

    def test_missing_launcher(self):
        with self.assertRaises(ValueError):
            publish.validate(self.file, "Other.exe")

    def test_reject_workspace_files(self):
        with ZipFile(self.file, "a") as z:
            z.writestr("Game/.env", "test")
        with self.assertRaises(ValueError):
            self.send()
        self.assertFalse(self.calls)

    def test_archive_path_boundary(self):
        with ZipFile(self.file, "a") as z:
            z.writestr("../extra", "test")
        with self.assertRaises(ValueError):
            self.send()

    def test_no_upload_without_opt_in(self):
        with patch.object(publish, "gh", self.cli):
            publish.main([str(self.file), "--entry", "Win64/Game.exe",
                          "--build", "6", "--revision", "a1234567"])
        self.assertFalse(self.calls)

    def test_reject_invalid_revision(self):
        with self.assertRaises(ValueError):
            publish.publish(self.file, "Win64/Game.exe", 6, "not a revision")

    def test_split_download_matches(self):
        with patch.object(publish, "MAX_PART", 128):
            self.send()
        parts = sorted(n for n in self.files if ".zip." in n)
        self.assertGreater(len(parts), 1)
        self.assertEqual(b"".join(self.files[n] for n in parts), self.file.read_bytes())
