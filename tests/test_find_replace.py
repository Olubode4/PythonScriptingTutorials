from __future__ import annotations

from pathlib import Path

from pytools.csv_clean import clean_csv


def test_csv_clean(tmp_path: Path):
    src = tmp_path / "in.csv"
    dst = tmp_path / "out.csv"
    src.write_text("Name, Age\nAlice,  \n ,\nBob,30\n", encoding="utf-8")
    clean_csv(src, dst, drop_empty=True)
    lines = dst.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "name,age"
    assert "Bob,30" in lines
    assert "Alice" not in "\n".join(lines)  # row dropped for being empty
