"""POSIX local coordinator. No merge, network or paid service calls."""
import argparse
import fcntl
import os
from pathlib import Path
import signal
import subprocess
import sys
import time
from runner import HERE, reserve

root = HERE.parent
state = Path(os.getenv("HP_STATE", root / ".local")).resolve()
state.mkdir(exist_ok=True, parents=True)
stop = state / "STOP"
parser = argparse.ArgumentParser()
parser.add_argument("action", choices=["stop", "eval"])
args = parser.parse_args()
if args.action == "stop":
    stop.touch()
    sys.exit(0)

with (state / "worker.lock").open("a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if stop.exists():
        sys.exit("inhibited")
    attempt = reserve(state, "M0-001")
    out = state / f"attempt-{attempt}"
    out.mkdir()
    deadline = time.monotonic() + 300
    worker = subprocess.Popen([sys.executable, "Factory/evaluate.py", str(out)],
                              cwd=root, start_new_session=True)
    try:
        while worker.poll() is None:
            if stop.exists() or time.monotonic() >= deadline:
                sys.exit("halted, quarantining partial results")
            time.sleep(.05)
        if worker.returncode or stop.exists():
            sys.exit("no verdict")
        (out / "open-pass").touch()
    finally:
        if worker.poll() is None:
            os.killpg(worker.pid, signal.SIGKILL)
            worker.wait()
