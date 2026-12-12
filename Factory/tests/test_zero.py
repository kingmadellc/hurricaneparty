import json
import os
from pathlib import Path
import subprocess as sp
import tempfile
import time
import unittest

ROOT = Path(__file__).resolve().parents[2]


class Zero(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.dir = Path(temp.name)
        self.exe = self.dir / "probe"
        sp.run(["g++", "-std=c++20", "-Wall", "-Wextra", "-Werror", "-pedantic",
                "Tools/probe.cpp", "-o", self.exe], cwd=ROOT, check=True)

    def run_log(self, seed=17, log="0 120\n1 30\n-1 90\n", gravity="68"):
        return sp.run([self.exe, str(seed), gravity], input=log, text=True,
                      capture_output=True, timeout=5)

    def test_replay(self):
        a = self.run_log()
        self.assertEqual(a.returncode, 0)
        frames = [json.loads(x) for x in a.stdout.splitlines()]
        self.assertEqual(len(frames), 240)
        self.assertEqual(frames[0]["z_um"], 999932)
        self.assertEqual(frames[-1]["tick"], 240)
        self.assertEqual(frames[-1]["z_um"], frames[-1]["water_um"])
        self.assertTrue(frames[-1]["contact"])
        for _ in range(10):
            self.assertEqual(a.stdout, self.run_log().stdout)
        self.assertNotEqual(a.stdout, self.run_log(18).stdout)
        self.assertNotEqual(a.stdout, self.run_log(gravity="69").stdout)
        b = self.run_log(log="0 120\n0 30\n-1 90\n").stdout.splitlines()
        self.assertEqual(next(i for i, pair in enumerate(zip(a.stdout.splitlines(), b), 1)
                              if pair[0] != pair[1]), 121)

    def test_invalid(self):
        for bad in ["", "2 1", "0 0", "0 108001", "x", "1 3\n0", "1 1.5"]:
            self.assertNotEqual(self.run_log(log=bad).returncode, 0)
        self.assertNotEqual(self.run_log(gravity="-1").returncode, 0)

    def test_stop(self):
        env = dict(os.environ, HP_STATE=str(self.dir))
        cmd = ["python3", "Factory/run.py"]
        sp.run(cmd + ["stop"], cwd=ROOT, env=env, check=True)
        self.assertNotEqual(sp.run(cmd + ["eval"], cwd=ROOT, env=env).returncode, 0)

    def test_budget(self):
        from runner import reserve
        for _ in range(5):
            reserve(self.dir, "M0-001")
        with self.assertRaises(RuntimeError):
            reserve(self.dir, "M0-001")
        with self.assertRaises(Exception):
            reserve(self.dir, "unknown")
