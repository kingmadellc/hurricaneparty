"""Check PR metadata and the leading date of each decision in the ledger."""

from datetime import date
import os
from pathlib import Path
import re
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


def main():
    title_ok = valid_title(os.environ.get("PR_TITLE", ""))
    if not title_ok:
        print("::error::Use one ID and a sentence-case summary, e.g. OPS-001 · Repository hygiene. "
              "Omit colons and em dashes.")
    errors = ledger_errors(Path("DECISIONS.md").read_text(encoding="utf-8"))
    for line in errors:
        print(f"::error file=DECISIONS.md,line={line}::Start the decision with a valid "
              "YYYY-MM-DD date in America/Los_Angeles.")
    return 1 if errors or not title_ok else 0


if __name__ == "__main__":
    sys.exit(main())
