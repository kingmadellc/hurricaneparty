"""Check the PR title, record ownership and decision dates."""

from datetime import date
import os
from pathlib import Path
import re
import subprocess
import sys

TITLE = re.compile(r"^(CR|M0|OPS)-\d{3}(-[A-Z0-9-]+)? · .+$", re.ASCII)
OTHER_ID = re.compile(r"\b(?:CR|M0|OPS)-[0-9]{3}\b")


def valid_title(title):
    if not TITLE.fullmatch(title):
        return False
    summary = title.partition(" · ")[2]
    return (
        summary == summary.strip()
        and not summary[0].islower()
        and not any(char in summary for char in ":—·\r")
        and not OTHER_ID.search(summary)
    )


def ledger_errors(text):
    """Return line numbers of entries without a real, zero-padded calendar date."""
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        # A handoff can include Markdown tables and supporting paragraphs.
        line = line.strip()
        if not line or line.startswith("|"):
            continue
        if line.startswith("#"):
            line = line.lstrip("# ").strip()
        if not re.match(r"\d", line) and line.count("·") < 2:
            continue
        stamp = line.split(maxsplit=1)[0]
        try:
            if date.fromisoformat(stamp).isoformat() != stamp:
                errors.append(number)
        except ValueError:
            errors.append(number)
    return errors


FROZEN = {"decisions.md", "progress.md", "art/asset_ledger.md", "design/creative-index.md"}
ENTRY = re.compile(r"^\d{4}-\d{2}-\d{2} · [^·\s][^·]* · \S")


def record_errors(title, prior, changed, read):
    """A draft owns one new directory. A merged record is immutable."""
    key = title.partition(" · ")[0]
    folder = f"Records/{key}/"
    if key == "CR-011" or key.startswith("CR-011-"):
        yield "CR-011 is retired."
    if any(path.casefold().startswith(folder.casefold()) for path in prior):
        yield "This record already exists on the base. Use a new ID or revision."
    if folder + "README.md" not in changed:
        yield f"Add dated progress in {folder}README.md."
    if any(p.lower().startswith("art/") and not p.lower().endswith(".md") for p in changed):
        if folder + "assets.md" not in changed:
            yield f"Record the art changes in {folder}assets.md."

    for path in sorted(changed):
        lower = path.casefold()
        if lower in FROZEN:
            yield f"Historical ledger {path} is frozen. Write under {folder}."
        if lower.split("/")[0] != "records":
            continue
        if path not in {folder + f for f in ("README.md", "decisions.md", "assets.md")}:
            yield f"Only README.md, decisions.md and assets.md under {folder} are allowed."
            continue
        text = read(path)
        if not text or not text.strip():
            yield f"Expected a nonempty Markdown file at {path}."
            continue
        first = text.strip().splitlines()[0]
        if path.endswith("/README.md"):
            if (not ENTRY.match(first) or first.split(" · ", 2)[1] != key
                    or ledger_errors(first)):
                yield f"Start {path} with YYYY-MM-DD · {key} · Summary."
        if path.endswith("/decisions.md"):
            invalid = set(ledger_errors(text))
            for number, line in enumerate(text.splitlines(), 1):
                if line.strip() and not ENTRY.match(line.strip()):
                    invalid.add(number)
            for number in sorted(invalid):
                yield f"{path} line {number} needs YYYY-MM-DD · ID · Decision."


def git_paths(*args):
    paths = subprocess.check_output(["git", *args]).decode("utf-8")
    return set(paths.split("\0")) - {""}


def read_record(path):
    file = Path(path)
    if file.is_file() and not file.is_symlink():
        return file.read_text(encoding="utf-8")
    return None


def main():
    title = os.environ.get("PR_TITLE", "")
    title_ok = valid_title(title)
    if not title_ok:
        print("::error::Use one ID and a sentence-case summary, e.g. OPS-001 · Repository hygiene. "
              "Omit colons and em dashes.")
    errors = ledger_errors(Path("DECISIONS.md").read_text(encoding="utf-8"))
    for line in errors:
        print(f"::error file=DECISIONS.md,line={line}::Start the decision with a valid "
              "YYYY-MM-DD date in America/Los_Angeles.")
    if errors or not title_ok:
        return 1
    # On pull_request, GitHub checks out the test merge. Compare to its base,
    # so only this PR's changes count even when another draft landed first.
    base = os.environ.get("PR_BASE_SHA", "HEAD^1")
    prior = git_paths("ls-tree", "-rz", "--name-only", base, "--", "Records")
    changed = git_paths("diff", "-z", "--name-only", "--no-renames", base, "HEAD", "--")
    problems = list(record_errors(title, prior, changed, read_record))
    for problem in problems:
        print(f"::error::{problem}")
    return int(bool(problems))


if __name__ == "__main__":
    sys.exit(main())
