"""Build the local navigation page from tracked record files, without a Git write."""

from pathlib import Path
import subprocess


def render(paths):
    files = set(paths)
    lines = [
        "# Project records",
        "",
        "[PR status](https://github.com/kingmadellc/hurricaneparty/pulls?q=is%3Apr) · "
        "[Earlier progress](../progress.md) · [Earlier decisions](../DECISIONS.md) · "
        "[Earlier assets](../Art/ASSET_LEDGER.md) · [Creative snapshot](../Design/Creative-Index.md)",
        "",
        "| ID and progress | Decisions | Assets |",
        "|---|---|---|",
    ]
    for path in sorted(files):
        if not path.endswith("/README.md"):
            continue
        folder, key, _ = path.split("/")
        cells = [f"[{key}](../{path})"]
        for kind in ("decisions", "assets"):
            link = f"{folder}/{key}/{kind}.md"
            cells.append(f"[{kind.title()}](../{link})" if link in files else "")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    paths = subprocess.check_output(["git", "ls-files", "-z", "--", "Records"], cwd=root)
    output = root / ".local/Records.md"
    output.parent.mkdir(exist_ok=True)
    output.write_text(render(paths.decode("utf-8").split("\0")), encoding="utf-8")
    print(output)
