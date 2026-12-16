"""Tie a Build 8 package to its private comparison. This does not assess footage."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "Design/Build8/inputs.json"
CHECKS = ("actual_playable", "wardrobe", "stance_and_landing", "cast_and_biscuit",
          "handling_and_saves", "matched_cameras", "clean_launch")
ROLES = {"feedback", "handoff", "canon", "wardrobe", "suit_and_glasses", "motion", "study", "biscuit",
         "cast_first", "cast_local", "cast_shop", "wordmark", "icon"}


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def inputs_digest():
    files = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(files, dict) or set(files) != ROLES:
        raise ValueError("Missing or unexpected Build 8 reference role.")
    paths = set()
    for role, entry in files.items():
        if (not isinstance(entry, dict) or set(entry) != {"path", "sha256", "record"} or
                not all(isinstance(v, str) and v for v in entry.values())):
            raise ValueError(f"Malformed Build 8 reference for {role}.")
        path = (ROOT / entry["path"]).resolve()
        if not path.is_relative_to(ROOT) or path in paths or not path.is_file():
            raise ValueError(f"Missing or duplicate Build 8 reference for {role}.")
        paths.add(path)
        if path.suffix in (".txt", ".md"):
            # Windows checkouts can use CRLF.
            digest = hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        else:
            digest = sha(path)
        if digest != entry["sha256"]:
            raise ValueError(f"Review the reference change for {role} against {entry['record']}.")
    return hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()


def sidecar(package):
    return package.with_name(package.name + ".build8.json")


def exclude_review_files(package, clips):
    sizes = {Path(clip["path"]).stat().st_size for clip in clips.values()}
    hashes = {clip["sha256"] for clip in clips.values()}
    with ZipFile(package) as archive:
        for entry in archive.infolist():
            if entry.filename.lower().endswith(".build8.json"):
                raise ValueError("Keep the local review outside the package.")
            if entry.file_size in sizes:
                with archive.open(entry) as member:
                    if hashlib.file_digest(member, "sha256").hexdigest() in hashes:
                        raise ValueError("Keep the comparison clips outside the package.")


def evidence(package, baseline, revision, model, before, after, digest):
    if not all(re.fullmatch("[a-fA-F0-9]{7,64}", s) for s in (baseline, revision)):
        raise ValueError("Supply the source commit or snapshot hashes for both builds.")
    if (baseline.lower().startswith(revision.lower()) or revision.lower().startswith(baseline.lower())
            or not model.strip()):
        raise ValueError("Identify the loaded rider and distinct Build 7 and 8 sources.")
    clips = {}
    for role, path in (("before", before), ("after", after)):
        if not path.is_file() or not path.stat().st_size or path.suffix.lower() not in {
                ".mp4", ".mov", ".webm", ".mkv", ".avi"}:
            raise ValueError(f"Supply a local {role} gameplay clip.")
        clips[role] = {"path": str(path.resolve()), "sha256": sha(path)}
    if clips["before"]["sha256"] == clips["after"]["sha256"]:
        raise ValueError("The two gameplay captures are identical.")
    exclude_review_files(package, clips)
    return {"build": 8, "build7_revision": baseline, "revision": revision, "model": model,
            "package_sha256": digest, "inputs_sha256": inputs_digest(), **clips}


def prepare(package, baseline, revision, model, before, after):
    report = evidence(package, baseline, revision, model, before, after, sha(package))
    report["checks"] = dict.fromkeys(CHECKS, False)
    with sidecar(package).open("x", encoding="utf-8") as f:
        json.dump(report, f, indent=2)
        f.write("\n")


def check(package, revision, digest):
    try:
        report = json.loads(sidecar(package).read_text(encoding="utf-8-sig"))
        checks = report.pop("checks")
        expected = evidence(package, report["build7_revision"], revision, report["model"],
                            Path(report["before"]["path"]), Path(report["after"]["path"]), digest)
    except (OSError, KeyError, TypeError, AttributeError, json.JSONDecodeError) as exc:
        raise ValueError("Missing or invalid private review. Follow Design/Build8/README.md.") from exc
    if expected != report:
        raise ValueError("Build 8 package, footage, revision or inputs changed. Review this candidate.")
    if not isinstance(checks, dict) or set(checks) != set(CHECKS) or any(
            checks[k] is not True for k in CHECKS):
        raise ValueError("Complete the private Build 8 checks before publishing.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("inputs")
    create = sub.add_parser("prepare")
    verify = sub.add_parser("check")
    for cmd in (create, verify):
        cmd.add_argument("zip", type=Path)
        cmd.add_argument("--revision", required=True)
    create.add_argument("--baseline", required=True)
    create.add_argument("--model", required=True)
    create.add_argument("--before", required=True, type=Path)
    create.add_argument("--after", required=True, type=Path)
    args = parser.parse_args()
    try:
        if args.action == "inputs":
            print("Build 8 references verified", inputs_digest())
        elif args.action == "prepare":
            prepare(args.zip, args.baseline, args.revision, args.model, args.before, args.after)
            print("Unconfirmed review created beside the ZIP. Keep it private.")
        else:
            check(args.zip, args.revision, sha(args.zip))
            print("Build 8 record matches the local package and comparison files.")
    except (OSError, ValueError, BadZipFile) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
