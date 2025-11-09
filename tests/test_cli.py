from __future__ import annotations

import pytest
import pytools.cli as cli
from pathlib import Path

from typer.testing import CliRunner
from pytools.cli import csv_clean, hash_file, replace, app, main
from unittest.mock import patch

runner = CliRunner()


def test_csv_clean(tmp_path: Path):
    src = tmp_path / "in.csv"
    dst = tmp_path / "out.csv"
    src.write_text("Name, Age\nAlice,  \n ,\nBob,30\n", encoding="utf-8")
    csv_clean(src, dst, drop_empty=True)
    lines = dst.read_text(encoding="utf-8").splitlines()
    assert lines[0] == "name,age"
    assert "Bob,30" in lines
    assert "Alice" in "\n".join(lines)  # row dropped for being empty


def test_hash_file_calls_typer_echo_with_digest(tmp_path):
    f = tmp_path / "x.txt"
    f.write_text("content")
    digest_value = "ed7002b439e9ac845f22357d822bac1444730fbdb6016d3ec9432297b9ec9f73"
    with patch("pytools.cli.hash_file", return_value=digest_value), \
         patch("pytools.cli.typer.echo") as mock_echo:
        hash_file(path=f, algo="sha256")
    mock_echo.assert_called_once_with(digest_value)


def test_replace(tmp_path: Path):

    p = tmp_path / "note.txt"
    result = "Updated {n} file(s)"
    p.write_text("hello world", encoding="utf-8")
    digest_value = "Updated 1 file(s)."
    with patch("pytools.cli.replace", return_value=digest_value), \
         patch("pytools.cli.typer.echo") as mock_echo:
        replace(tmp_path, "world", "python", ".txt")
        mock_echo.assert_called_once_with(digest_value)


def test_main_no_args_exits_with_usage_error():
    with pytest.raises(SystemExit) as e:
        cli.main()
    # Click typically exits 2 on usage errors
    assert e.value.code == 2


