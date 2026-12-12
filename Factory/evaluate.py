from baseline import literal
from itertools import zip_longest
import os
import hashlib
import json
from pathlib import Path
import subprocess as sp
import sys
import time
from runner import HERE, read

start = time.monotonic()
out = Path(sys.argv[1])
sp.run([sys.executable, "-m", "unittest", "discover", "Factory/tests", "-v"], env=dict(os.environ, PYTHONPATH=str(HERE)), check=True)
exe = out / "probe"
sp.run(["g++", "-std=c++20", "-O2", "-Wall", "-Wextra", "-Werror", "-pedantic",
        "Tools/probe.cpp", "-o", exe], check=True)
cfg = read("scenario.json")
if cfg.keys() != {"version", "seed", "gravity_um_tick2"} or cfg["version"] != 1:
    raise ValueError("unknown fixture version")
inputs = (HERE / "inputs.log").read_bytes()
trace = sp.check_output([exe, str(cfg["seed"]), str(cfg["gravity_um_tick2"])], input=inputs)
(out / "replay.jsonl").write_bytes(trace)
digest = hashlib.sha256(trace).hexdigest()
differences = [i for i, (x, y) in enumerate(zip_longest(literal(), map(json.loads, trace.splitlines())), 1) if x != y]
if differences:
    raise RuntimeError(f"first divergence tick {differences[0]}, {len(differences)} different frames")
if digest != (HERE / "reference.sha256").read_text().strip():
    raise RuntimeError("replay diverged")
with (out / "blender.log").open("w") as log:
    sp.run(["blender", "-b", "--factory-startup", "-t", "2", "--python-exit-code", "1",
            "-P", "Tools/blender_export.py", "--", out], env=dict(os.environ, BLENDER_USER_RESOURCES=str(out / "resources")), stdout=log, stderr=sp.STDOUT, check=True)
score = dict(commit=sp.check_output(["git", "rev-parse", "HEAD"], text=True).strip(),
             ticks=len(trace.splitlines()), sha256=digest, different_frames=len(differences),
             blender=json.loads((out / "marker.json").read_text()),
             seconds=time.monotonic()-start, holdout=None, promotion=False)
(out / "scorecard.json").write_text(json.dumps(score, indent=2))
print(score)
