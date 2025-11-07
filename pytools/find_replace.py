from __future__ import annotations

from pathlib import Path


def find_and_replace(root: str | Path, needle: str, repl: str, ext: str = ".txt") -> int:
    root_p = Path(root)
    count = 0
    for path in root_p.rglob(f"*{ext}"):
        text = path.read_text(encoding="utf-8")
        new = text.replace(needle, repl)
        if new != text:
            path.write_text(new, encoding="utf-8")
            count += 1
    return count
