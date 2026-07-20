"""Fail when a relative Markdown link points to a missing local file."""
from __future__ import annotations

import re
from pathlib import Path


LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    failures = []
    for document in root.rglob("*.md"):
        for target in LINK.findall(document.read_text(encoding="utf-8")):
            target = target.strip().split("#", 1)[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            resolved = (document.parent / target).resolve()
            if not resolved.exists():
                failures.append(f"{document.relative_to(root)} -> {target}")
    if failures:
        raise SystemExit("Broken local links:\n" + "\n".join(failures))
    print("All local Markdown links resolve.")


if __name__ == "__main__":
    main()
