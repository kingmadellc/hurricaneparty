"""Set up private Windows releases or retrieve a verified ZIP without launching it."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile

import publish


def setup():
    owner = publish.REPO.split("/")[0]
    if publish.gh("api", "user", "--jq", ".login").strip() != owner:
        raise ValueError(f"Setup requires the {owner} account on github.com.")
    try:
        publish.check_destination()
    except subprocess.CalledProcessError as exc:
        if str(json.loads(exc.output or "{}").get("status")) != "404":
            raise
        publish.gh("repo", "create", publish.REPO, "--private", "--add-readme")
        publish.check_destination()


def select_tag(build, tag):
    if build < 1:
        raise ValueError("Supply a positive Windows build number.")
    releases = publish.gh("api", f"repos/{publish.REPO}/releases?per_page=100",
                          "--paginate", "--jq", ".[] | @json")
    pattern = re.compile(rf"win-{build}-[a-fA-F0-9]{{7,12}}-[a-f0-9]{{12}}")
    matches = []
    for line in releases.splitlines():
        item = json.loads(line)
        name = item["tag_name"]
        if (item.get("draft") is False and item.get("prerelease") is False
                and pattern.fullmatch(name) and (tag is None or tag == name)):
            matches.append(name)
    if not matches:
        raise ValueError(f"No matching published release for Windows Build {build}.")
    if len(matches) > 1:
        raise ValueError("Choose an exact release with --tag from " + ", ".join(matches))
    return matches[0]


def verify(folder, name, prefix):
    if any(p.is_symlink() or not p.is_file() for p in folder.iterdir()):
        raise ValueError("Unexpected release entry.")
    manifest = folder / "SHA256SUMS.txt"
    if not manifest.exists() or manifest.stat().st_size > 256:
        raise ValueError("Missing or invalid checksum file.")
    match = re.fullmatch(r"([0-9a-f]{64})  " + re.escape(name) + r"\n?",
                         manifest.read_text(encoding="ascii"))
    if not match or not match[1].startswith(prefix):
        raise ValueError("The checksum file does not match the requested release.")

    archive = folder / name
    parts = sorted(p for p in folder.iterdir() if p != manifest)
    if parts != [archive]:
        if (not 2 <= len(parts) <= 998 or
                any(p.name != f"{name}.{i:03d}" or not p.stat().st_size
                    for i, p in enumerate(parts, 1))):
            raise ValueError("Unexpected assets or missing ZIP parts.")
        with archive.open("xb") as dest:
            for part in parts:
                with part.open("rb") as src:
                    shutil.copyfileobj(src, dest, publish.BLOCK)
    if publish.sha([archive]) != match[1] or not zipfile.is_zipfile(archive):
        raise ValueError("Downloaded ZIP failed verification.")
    return archive


def get(build, output, tag=None):
    publish.check_destination()
    selected = select_tag(build, tag)
    name = f"HurricaneParty-{selected}.zip"
    output.mkdir(parents=True, exist_ok=True)
    target = output / name
    if target.exists():
        raise FileExistsError(f"{target} exists. Choose another folder with --output.")
    with tempfile.TemporaryDirectory(dir=output) as tmp:
        publish.gh("release", "download", selected, "--repo", publish.REPO, "--dir", tmp)
        archive = verify(Path(tmp), name, selected.rsplit("-", 1)[1])
        # Link within the same volume so a racing download can never be overwritten.
        os.link(archive, target)
    return target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("setup", help="Check or create the owner's private repository")
    download = commands.add_parser("get", help="Download one published Windows build")
    download.add_argument("build", type=int)
    download.add_argument("--tag", help="Exact release tag when several match")
    download.add_argument("--output", type=Path, default=Path.home() / "Downloads",
                          help="Destination directory on a volume supporting hard links")
    args = parser.parse_args()
    try:
        if args.action == "setup":
            setup()
            print("Verified private destination", publish.REPO)
        else:
            print("Verified Windows ZIP", get(args.build, args.output, args.tag))
    except subprocess.CalledProcessError:
        parser.exit(1, "GitHub CLI failed. Check sign-in and private repository access.\n")
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
