from __future__ import annotations

import hashlib
import shutil
from pathlib import Path
from typing import Iterable


def safe_filename(name: str) -> str:
    keep = []
    for ch in name:
        if ch.isalnum() or ch in "._-()[] 한글가나다라마바사아자차카타파하김나중간고사보고서":
            keep.append(ch)
        else:
            keep.append("_")
    return "".join(keep).strip("._ ") or "uploaded_file"


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def save_bytes(data: bytes, target_dir: Path, filename: str) -> Path:
    target_dir.mkdir(parents=True, exist_ok=True)
    path = target_dir / safe_filename(filename)
    path.write_bytes(data)
    return path


def copy_unique(paths: Iterable[Path], target_dir: Path) -> list[Path]:
    target_dir.mkdir(parents=True, exist_ok=True)
    copied = []
    for p in paths:
        dest = target_dir / safe_filename(p.name)
        if p.resolve() != dest.resolve():
            shutil.copy2(p, dest)
        copied.append(dest)
    return copied


def truncate(text: str, length: int = 1200) -> str:
    if len(text) <= length:
        return text
    return text[:length] + "..."
