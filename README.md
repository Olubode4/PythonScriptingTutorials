## Packaging tools for Python code delivery

A few of the **CLI package** tools for shipping python code:

* typed code (mypy --strict)
* style gates (ruff, black)
* tests (pytest + coverage)
* uv build artifact (wheel)


## Lesson objectives: 
Pick 3 tiny utilities you know from Java and re-implement

Examples:
* csv-clean: read CSV, normalize headers, drop empty rows.
* hash-file: compute SHA256/MD5 for a file or folder.
* find-replace: recursive text replacement with backups.

Keep each command 30–60 lines. The point is polish, not size.

## Create workspace

`uv venv && source .venv/bin/activate`

`uv pip install -U pip setuptools wheel`

## Project scaffold (copy-paste): new packages

`mkdir -p pytools/{pytools,tests}`

`touch pytools/pytools/__init__.py`

`touch pytools/pytools/cli.py`

`touch pytools/pytools/csv_clean.py`

`touch pytools/pytools/hash_file.py`

`touch pytools/pytools/find_replace.py`

`touch pytools/tests/test_csv_clean.py`

`touch pytools/tests/test_hash_file.py`

`touch pytools/tests/test_find_replace.py`

## Installation steps to run the code

* pyproject.toml (with tools configured)
* Install dev deps `uv pip install -e ".[dev]"`
* Code examples (minimal but idiomatic) 
  
  `pytools/cli.py`

  `pytools/csv_clean.py`

  `pytools/hash_file.py`
  
  `pytools/find_replace.py`

* Tests (pytest + parametrize)
 
  `tests/test_hash_file.py`

  `tests/test_csv_clean.py`

  `tests/test_find_replace.py`

* Quality gates & commands
   
    Lint & format
   
   `uv run ruff check .` or `uv run --active ruff check tests`

   `uv run black --check .` or `uv run --active black --check .`
   
   `uv run mypy --strict pytools`

* Tests + coverage

  `uv run pytest -q --cov=pytools --cov-report=term-missing`

* Local run

   `uv run pytools --help`

   `uv run pytools csv-clean data/in.csv data/out.csv`

   `uv run pytools hash-file README.md`

   `uv run pytools replace ./ "foo" "bar" --ext .md`

* Build artifact

    `uv build`       # produces a wheel/dist
