"""Print one version's CHANGELOG entry as release notes. Exits 1 if there is no entry.

Usage: release_notes.py <version> <changelog path>
"""
import re
import sys


def release_notes(changelog: str, version: str) -> str:
    entry = re.search(
        rf"^## \[{re.escape(version)}\][^\n]*\n(.*?)(?=^## \[|\Z)", changelog, re.M | re.S
    )
    if entry is None or not entry.group(1).strip():
        raise SystemExit(f"No CHANGELOG entry for {version}")

    # GitHub shows each newline in a release body as a line break, so join wrapped lines
    lines = []
    for line in entry.group(1).strip().splitlines():
        starts_block = not line.strip() or line.startswith(("#", "- "))
        if starts_block or not lines or not lines[-1] or lines[-1].startswith("#"):
            lines.append(line.rstrip())
        else:
            lines[-1] += " " + line.strip()
    return "\n".join(lines)


if __name__ == "__main__":
    with open(sys.argv[2], encoding="utf-8") as f:
        print(release_notes(f.read(), sys.argv[1]))
