from __future__ import annotations

import typer

from pathlib import Path
from .csv_clean import clean_csv
from .find_replace import find_and_replace
from .hash_file import hash_path

app = typer.Typer(help="Tiny, typed utilities")


@app.command()
def csv_clean(
    src: Path,
    dst: str,
    drop_empty: bool = True,
) -> None:
    """Normalize headers, optionally drop empty rows."""
    clean_csv(src, dst, drop_empty=drop_empty)


@app.command()
def hash_file(path: Path, algo: str = "sha256") -> None:
    """Hash a file or all files in a directory."""
    digest = hash_path(path, algo=algo)
    typer.echo(digest)


@app.command()
def replace(root: Path, needle: str, repl: str, ext: str = ".txt") -> None:
    """Find/replace recursively under root for files with given extension."""
    n = find_and_replace(root, needle, repl, ext)
    typer.echo(f"Updated {n} file(s).")


def main():
    app()


if __name__ == "__main__":
    main()
