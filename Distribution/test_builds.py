import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import builds
import publish


class PrivateBuilds(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.output = self.root / "Downloads"
        self.output.mkdir()
        self.login = publish.REPO.split("/")[0]
        self.repo = dict(full_name=publish.REPO, private=True, visibility="private")
        self.status = None
        self.calls = []
        self.assets = {}
        self.releases = []
        mock = patch.object(publish, "gh", self.cli)
        mock.start()
        self.addCleanup(mock.stop)

    def cli(self, *args):
        self.calls.append(args)
        if args[:2] == ("api", "user"):
            return self.login + "\n"
        if args == ("api", "repos/" + publish.REPO):
            if self.status:
                raise subprocess.CalledProcessError(1, args, output=json.dumps({"status": self.status}))
            return json.dumps(self.repo)
        if args[:2] == ("repo", "create"):
            self.assertEqual(args[2], publish.REPO)
            self.assertIn("--private", args)
            self.assertIn("--add-readme", args)
            self.status = None
            return ""
        if (args[0] == "api" and "--paginate" in args and
                "repos/" + publish.REPO + "/releases?per_page=100" in args):
            self.assertEqual(args[args.index("--jq") + 1], ".[] | @json")
            return "\n".join(map(json.dumps, self.releases))
        if args[:2] == ("release", "download"):
            self.assertEqual(args[2], self.tag)
            self.assertEqual(args[args.index("--repo") + 1], publish.REPO)
            folder = Path(args[args.index("--dir") + 1])
            for name, data in self.assets.items():
                (folder / name).write_bytes(data)
            return ""
        self.fail(args)

    def fixture(self, split=False):
        src = self.root / "fixture.zip"
        with ZipFile(src, "w") as z:
            z.writestr("Win64/Launcher.exe", b"fixture" * 80)
        self.data = src.read_bytes()
        digest = publish.sha([src])
        self.tag = f"win-6-abcdef0-{digest[:12]}"
        self.filename = f"HurricaneParty-{self.tag}.zip"
        with patch.object(publish, "MAX_PART", 128 if split else publish.MAX_PART):
            parts = publish.stage(src, self.filename, self.root)
        self.assets = {p.name: p.read_bytes() for p in parts}
        self.assets["SHA256SUMS.txt"] = f"{digest}  {self.filename}\r\n".encode("ascii")
        self.releases = [dict(tag_name=self.tag, draft=False, prerelease=False)]

    def test_setup_existing_never_creates(self):
        builds.setup()
        self.assertTrue(all(a[0] == "api" for a in self.calls))

    def test_setup_missing_then_recheck(self):
        self.status = "404"
        builds.setup()
        self.assertEqual(self.calls[-2][:2], ("repo", "create"))
        self.assertEqual(self.calls[-1], ("api", "repos/" + publish.REPO))

    def test_setup_wrong_account_or_forbidden(self):
        self.status = "403"
        with self.assertRaises((subprocess.CalledProcessError, ValueError)):
            builds.setup()
        self.status = "404"
        self.login = "another-account"
        with self.assertRaises(ValueError):
            builds.setup()
        self.assertTrue(all(a[0] == "api" for a in self.calls))

    def test_public_destination_stops_both_commands(self):
        self.repo.update(private=False, visibility="public")
        with self.assertRaises(ValueError):
            builds.setup()
        with self.assertRaises(ValueError):
            builds.get(6, self.output)
        self.assertTrue(all(a[0] == "api" for a in self.calls))

    def test_single_zip(self):
        self.fixture()
        path = builds.get(6, self.output)
        self.assertEqual(path, self.output / self.filename)
        self.assertEqual(path.read_bytes(), self.data)
        self.assertEqual(list(self.output.iterdir()), [path])

    def test_split_zip(self):
        self.fixture(split=True)
        self.assertEqual(builds.get(6, self.output).read_bytes(), self.data)

    def test_reject_unpublished_and_other_numbers(self):
        self.fixture()
        item = self.releases[0]
        self.releases = [dict(item, draft=True), dict(item, prerelease=True),
                         dict(item, tag_name=self.tag.replace("win-6-", "win-60-"))]
        with self.assertRaises(ValueError):
            builds.get(6, self.output)
        self.assertFalse(any(a[0] == "release" for a in self.calls))

    def test_ambiguous_requires_explicit_matching_tag(self):
        self.fixture()
        self.releases.append(dict(self.releases[0], tag_name=self.tag.replace("abcdef0", "abcdef1")))
        with self.assertRaises(ValueError):
            builds.get(6, self.output)
        with self.assertRaises(ValueError):
            builds.get(6, self.output, tag="missing")
        self.assertEqual(builds.get(6, self.output, tag=self.tag).read_bytes(), self.data)

    def test_missing_part(self):
        self.fixture(split=True)
        del self.assets[self.filename + ".002"]
        with self.assertRaises(ValueError):
            builds.get(6, self.output)
        self.assertFalse(list(self.output.iterdir()))

    def test_bad_manifest_unexpected_file_or_corrupt_zip(self):
        self.fixture()
        for change in ({"SHA256SUMS.txt": b"0" * 64 + b"  " + self.filename.encode()},
                       {"SHA256SUMS.txt": b"invalid"}, {"extra": b"extra"},
                       {self.filename: self.data + b"corrupt"}):
            with patch.dict(self.assets, change), self.assertRaises(ValueError):
                builds.get(6, self.output)
            self.assertFalse(list(self.output.iterdir()))

    def test_never_replace_local_file(self):
        self.fixture()
        local = self.output / self.filename
        local.write_bytes(b"keep")
        with self.assertRaises(FileExistsError):
            builds.get(6, self.output)
        self.assertEqual(local.read_bytes(), b"keep")
