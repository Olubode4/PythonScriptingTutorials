from __future__ import annotations
from pathlib import Path
from pytools.find_replace import find_and_replace


def test_replace(tmp_path: Path):
    p = tmp_path / "note.txt"
    p.write_text("hello world", encoding="utf-8")
    n = find_and_replace(tmp_path, "world", "python", ".txt")
    assert n == 1
    assert p.read_text(encoding="utf-8") == "hello python"
