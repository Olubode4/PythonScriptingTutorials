from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class CleanConfig:
    drop_empty: bool = True


def normalize_header(h: str) -> str:
    print("normalize_header:", h)
    return "_".join(h.strip().lower().split())


def clean_csv(src: str | Path, dst: str | Path, drop_empty: bool = True) -> None:
    cfg = CleanConfig(drop_empty=drop_empty)
    src_p, dst_p = Path(src), Path(dst)
    rows: list[list[str]] = []
    with src_p.open(newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = [normalize_header(h) for h in next(reader)]
        for row in reader:
            if not cfg.drop_empty or any(c.strip() for c in row):
                rows.append(row)

    dst_p.parent.mkdir(parents=True, exist_ok=True)
    with dst_p.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
