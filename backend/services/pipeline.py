from __future__ import annotations

from pathlib import Path
from typing import Iterable

from backend.core.config import ANALYZED_DIR, DOCUMENTS_DIR, TEXT_EXTENSIONS, IMAGE_EXTENSIONS, AUDIO_EXTENSIONS, VECTOR_DIR
from backend.services.document_loader import load_documents, split_documents
from backend.services.vector_store import build_vectorstore, save_vectorstore


def default_data_paths(include_documents: bool = True, include_analyzed_sources: bool = True) -> list[Path]:
    paths: list[Path] = []
    exts = TEXT_EXTENSIONS | IMAGE_EXTENSIONS | AUDIO_EXTENSIONS
    if include_documents and DOCUMENTS_DIR.exists():
        paths.extend([p for p in DOCUMENTS_DIR.rglob("*") if p.is_file() and p.suffix.lower() in exts])
    if include_analyzed_sources and ANALYZED_DIR.exists():
        paths.extend([p for p in ANALYZED_DIR.rglob("*") if p.is_file() and p.suffix.lower() in exts])
    return sorted(paths)


def dedupe_paths(paths: Iterable[Path]) -> list[Path]:
    seen = set()
    result = []
    for p in paths:
        if not p.exists() or not p.is_file():
            continue
        key = str(p.resolve())
        if key not in seen:
            seen.add(key)
            result.append(p)
    return result


def build_rag_index(paths: Iterable[Path], api_key: str, vision_model: str = "gpt-4o-mini", stt_model: str = "whisper-1"):
    unique_paths = dedupe_paths(paths)
    docs = load_documents(unique_paths, api_key=api_key, vision_model=vision_model, stt_model=stt_model)
    chunks = split_documents(docs)
    db = build_vectorstore(chunks, api_key=api_key)
    save_vectorstore(db, VECTOR_DIR)
    return db, docs, chunks, unique_paths
