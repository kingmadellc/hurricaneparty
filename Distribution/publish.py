"""Verify an existing Windows package, then optionally publish it privately."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
import zipfile

REPO = "kingmadellc/hurricaneparty-builds"
MAX_PART = 1900 * 1024 * 1024
BLOCK = 1024 * 1024


def gh(*args):
    return subprocess.check_output(
        ["gh", *args], text=True, encoding="utf-8",
        env={**os.environ, "GH_HOST": "github.com", "GH_PROMPT_DISABLED": "1"})


def check_destination():
    data = json.loads(gh("api", "repos/" + REPO))
    if (data.get("full_name") != REPO or data.get("private") is not True or
            data.get("visibility") != "private"):
        raise ValueError("Only the dedicated private builds repository is allowed.")


def validate(path, entry):
    if not path.is_file() or path.suffix.lower() != ".zip":
        raise ValueError("Supply the tested Windows ZIP.")
    with zipfile.ZipFile(path) as z:
        seen = set()
        for i in z.infolist():
            p = PurePosixPath(i.filename.lower())
            if (p.is_absolute() or ".." in p.parts or ":" in i.filename or
                    "\\" in i.filename or str(p) in seen or ".git" in p.parts or
                    p.name.startswith(".env") or p.suffix in {".key", ".pem", ".pfx"} or
                    (i.external_attr >> 16) & 0o170000 == 0o120000):
                raise ValueError("Review unsafe or duplicate package entry " + i.filename)
            seen.add(str(p))
        if entry not in z.namelist() or z.getinfo(entry).is_dir() or not z.getinfo(entry).file_size:
            raise ValueError("The launch file must exist in the ZIP.")
        if z.testzip() is not None:
            raise ValueError("Corrupt ZIP member.")


def sha(files):
    h = hashlib.sha256()
    for file in files:
        with file.open("rb") as stream:
            for block in iter(lambda: stream.read(BLOCK), b""):
                h.update(block)
    return h.hexdigest()


def stage(path, name, folder):
    count = (path.stat().st_size + MAX_PART - 1) // MAX_PART
    if count > 998:
        raise ValueError("Archive is too large for a release.")
    files = []
    with path.open("rb") as stream:
        for part in range(1, count + 1):
            target = folder / (name if count == 1 else f"{name}.{part:03d}")
            with target.open("wb") as dest:
                left = MAX_PART
                while left and (block := stream.read(min(BLOCK, left))):
                    dest.write(block)
                    left -= len(block)
            files.append(target)
    return files


def publish(path, entry, build, revision):
    if build < 1 or not re.fullmatch("[a-fA-F0-9]{7,64}", revision):
        raise ValueError("Use a positive build number and actual source revision hash.")
    validate(path, entry)
    digest = sha([path])
    if build == 8:
        if __package__:
            from . import build8
        else:
            import build8
        build8.check(path, revision, digest)
    check_destination()
    tag = f"win-{build}-{revision[:12]}-{digest[:12]}"
    name = f"HurricaneParty-{tag}.zip"
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        parts = stage(path, name, folder)
        if sha(parts) != digest:
            raise ValueError("Package changed while staging.")
        sums = folder / "SHA256SUMS.txt"
        sums.write_text(f"{digest}  {name}\n", encoding="ascii")
        title = f"Hurricane Party | Windows Build {build}"
        notes = f"Source revision {revision}\n\nZIP SHA-256 {digest}"
        if len(parts) > 1:
            notes += "\n\nDownload all numbered parts. Join in order or use 7-Zip on .001."
        check_destination()
        gh("release", "create", tag, *[str(f) for f in parts], str(sums),
           "--repo", REPO, "--draft", "--title", title, "--notes", notes)
        returned = folder / "download"
        returned.mkdir()
        gh("release", "download", tag, "--repo", REPO, "--dir", str(returned))
        if ({f.name for f in returned.iterdir()} != {f.name for f in parts + [sums]} or
                (returned / sums.name).read_bytes() != sums.read_bytes() or
                sha([returned / f.name for f in parts]) != digest):
            raise ValueError(f"Verification failed. Left {tag} as a draft.")
        check_destination()
        gh("release", "edit", tag, "--repo", REPO, "--draft=false")
        print(f"https://github.com/{REPO}/releases/tag/{tag}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("zip", type=Path)
    ap.add_argument("--entry", required=True, help="Relative launcher path in the archive")
    ap.add_argument("--build", required=True, type=int)
    ap.add_argument("--revision", required=True, help="Original source commit or snapshot digest")
    ap.add_argument("--publish", action="store_true", help="Upload after local checks")
    args = ap.parse_args(argv)
    if args.publish:
        publish(args.zip, args.entry, args.build, args.revision)
    else:
        validate(args.zip, args.entry)
        print("Local archive integrity OK. No upload.", sha([args.zip]))


if __name__ == "__main__":
    main()
