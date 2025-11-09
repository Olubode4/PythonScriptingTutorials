from __future__ import annotations

import pytest
from pathlib import Path

from pytools.hash_file import hash_path


def test_hash_file(tmp_path: Path):
    p = tmp_path / "a.txt"
    p.write_text("hello", encoding="utf-8")
    digest = hash_path(p, "md5")
    assert len(digest) == 32


def test_hash_dir(tmp_path: Path):
    (tmp_path / "a").write_text("x", encoding="utf-8")
    (tmp_path / "b").write_text("y", encoding="utf-8")
    digest = hash_path(tmp_path, "sha1")
    assert len(digest) == 40


def test_file_not_found_error(tmp_path: Path):
    with pytest.raises(FileNotFoundError) as excinfo:
        hash_path(tmp_path / "nonexistent.txt", "md5")
    assert f"nonexistent.txt" in str(excinfo.value)
