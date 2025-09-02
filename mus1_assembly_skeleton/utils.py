from __future__ import annotations

from pathlib import Path
from datetime import datetime
from typing import List, Tuple
import re

SECTION_TO_TYPE = {
    "open field/arean habitation": "OF",
    "novel object | familiarization session": "FAM",
    "novel object | recognition session": "NOV",
    "elevated zero maze": "EZM",
    "rota rod": "RR",
}


def _is_int(s: str) -> bool:
    try:
        int(s)
        return True
    except Exception:
        return False


def _parse_date_mdY(s: str) -> datetime | None:
    s = (s or "").strip()
    if not s:
        return None
    fmts = ["%m/%d/%Y", "%m/%d/%y"]
    for fmt in fmts:
        try:
            return datetime.strptime(s, fmt)
        except Exception:
            continue
    return None


def extract_subject_experiment_records(csv_path: Path) -> List[Tuple[int, str, str]]:
    txt = csv_path.read_text(encoding="utf-8", errors="ignore")
    lines = [l.strip() for l in txt.splitlines()]
    current_section: str | None = None
    out: List[Tuple[int, str, str]] = []

    i = 0
    while i < len(lines):
        raw = lines[i]
        cols = [c.strip() for c in raw.split(",")]
        key = cols[0].strip().lower()
        if key in SECTION_TO_TYPE:
            current_section = SECTION_TO_TYPE[key]
            i += 2
            continue
        if current_section and cols and _is_int(cols[0]):
            try:
                tag = int(cols[0])
            except Exception:
                tag = None
            if tag is not None and len(cols) >= 5:
                d = _parse_date_mdY(cols[4])
                if d:
                    out.append((tag, current_section, d.strftime("%Y-%m-%d")))
        i += 1
    return out


