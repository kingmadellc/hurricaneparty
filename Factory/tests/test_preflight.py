"""Frozen open checks for M0-004. No installed tool or evaluator needed."""
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


PROJECT = {
    "FileVersion": 3, "EngineAssociation": "5.8",
    "Modules": [{"Name": "HurricaneParty", "Type": "Runtime", "LoadingPhase": "Default"}],
    "Plugins": [{"Name": "Niagara", "Enabled": True}, {"Name": "Water", "Enabled": True}],
}
FIXTURE = ("linux", "python311", "g++", "git", "git-lfs", "blender")
WINDOWS = ("win32", "cl.exe", "sdk", "gdk", "xbox", "editor", "ue58", "project")


class Inventory(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "PRIVATE_CANARY"
        self.engine = self.root / "UE_5.8"
        self.editor = self.file("UE_5.8/Engine/Binaries/Win64/UnrealEditor.exe")
        self.build = self.file("UE_5.8/Engine/Build/Build.version",
                               '{"MajorVersion":5,"MinorVersion":8,"PatchVersion":1}')
        self.project = self.file("HurricaneParty.uproject", json.dumps(PROJECT))
        self.sdk = self.file("Windows.h")
        self.gdk = self.file("XGameRuntime.h")
        self.tools = {name: str(self.file("bin/" + name))
                      for name in ("g++", "git", "git-lfs", "blender", "xbox", "cl.exe")}

    def file(self, name, data=""):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf-8")
        return path

    def snapshot(self):
        return {p: p.read_bytes() if p.is_file() else None for p in self.root.rglob("*")}

    def check(self, target, host, missing=(), version=(3, 11)):
        before = self.snapshot()
        out, err = io.StringIO(), io.StringIO()
        with (patch.dict(os.environ, {"HP_STATE": str(self.root / "state")}),
              patch.dict(sys.modules, {"run": None, "evaluate": None, "runner": None}),
              patch("subprocess.Popen", side_effect=AssertionError("launched a process")),
              patch("os.system", side_effect=AssertionError("launched a shell")),
              contextlib.redirect_stdout(out), contextlib.redirect_stderr(err)):
            import preflight
            code = preflight.main(["--target", target], host=host, version=version,
                                  which=self.tools.get, project=self.project,
                                  engine=self.engine, sdk=self.sdk, gdk=self.gdk)
        self.assertEqual(self.snapshot(), before)
        self.assertEqual(err.getvalue(), "")
        self.assertNotIn("PRIVATE_CANARY", out.getvalue())
        expected = {"scope": "inventory_only", "target": target,
                    "fixture": {k: k not in missing for k in FIXTURE},
                    "windows": {k: k not in missing for k in WINDOWS}}
        expected["fixture"]["linux"] = host == "linux"
        expected["windows"]["win32"] = host == "win32"
        self.assertEqual(json.loads(out.getvalue()), expected)
        self.assertEqual(code, 0 if all(expected[target].values()) else 1)

    def test_separate_hosts(self):
        for host in ("linux", "win32"):
            for target in ("fixture", "windows"):
                with self.subTest(host=host, target=target):
                    self.check(target, host)

    def test_fixture_tools(self):
        for name in ("g++", "git", "git-lfs", "blender"):
            with self.subTest(name=name), patch.dict(self.tools):
                del self.tools[name]
                self.check("fixture", "linux", [name])
        self.check("fixture", "linux", ["python311"], version=(3, 10))
        self.check("fixture", "linux", version=(3, 13))

    def test_vs_directory_is_insufficient(self):
        (self.root / "Microsoft Visual Studio").mkdir()
        del self.tools["cl.exe"]
        with patch.dict(os.environ, {"ProgramFiles": str(self.root)}):
            self.check("windows", "win32", ["cl.exe"])

    def test_xbox_is_discovery_only(self):
        del self.tools["xbox"]
        self.check("windows", "win32", ["xbox"])
        self.check("fixture", "linux", ["xbox"])

    def test_installation_markers(self):
        self.sdk = self.root
        self.gdk = self.root / "missing" / "XGameRuntime.h"
        self.editor.unlink()
        self.check("windows", "win32", ["sdk", "gdk", "editor"])
        self.sdk = self.gdk = self.project
        self.check("windows", "win32", ["sdk", "gdk", "editor"])

    def test_engine_metadata(self):
        for raw in ('{"MajorVersion":5,"MinorVersion":7}',
                    '{"MajorVersion":"5","MinorVersion":8}', "[]", "{PRIVATE_CANARY"):
            with self.subTest(raw=raw):
                self.build.write_text(raw, encoding="utf-8")
                self.check("windows", "win32", ["ue58"])
        self.build.unlink()
        self.check("windows", "win32", ["ue58"])

    def test_descriptor(self):
        plugins = PROJECT["Plugins"]
        for override in ({"EngineAssociation": "5.7"}, {"Modules": []},
                         {"Plugins": plugins[:1]},
                         {"Plugins": plugins + [{"Name": "PRIVATE_CANARY", "Enabled": True}]},
                         {"Plugins": plugins[:1] + [{"Name": "Water", "Enabled": 1}]}):
            with self.subTest(override=override):
                self.project.write_text(json.dumps(PROJECT | override), encoding="utf-8")
                self.check("windows", "win32", ["project"])
        for raw in ("{PRIVATE_CANARY", "null", '{"Plugins":[null]}'):
            self.project.write_text(raw, encoding="utf-8")
            self.check("windows", "win32", ["project"])
        self.project.unlink()
        self.check("windows", "win32", ["project"])

    def test_empty_worker(self):
        self.tools.clear()
        self.editor.unlink()
        self.build.unlink()
        self.sdk = self.gdk = None
        self.check("windows", "win32", ["g++", "git", "git-lfs", "blender", "cl.exe",
                                       "sdk", "gdk", "xbox", "editor", "ue58"])
