from __future__ import annotations

import hashlib

from pathlib import Path


def _hash_file(p: Path, algo: str = "sha256") -> str:
    h = hashlib.new(algo)
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def hash_path(path: str | Path, algo: str = "sha256") -> str:
    p = Path(path)
    if p.is_file():
        return _hash_file(p, algo)
    elif p.is_dir():
        # deterministic combined hash by name order
        h = hashlib.new(algo)
        for fp in sorted(p.rglob("*")):
            if fp.is_file():
                h.update(fp.name.encode())
                h.update(bytes.fromhex(_hash_file(fp, algo)))
        return h.hexdigest()
    raise FileNotFoundError(path)
