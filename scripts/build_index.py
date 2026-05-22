from __future__ import annotations

from backend.core.config import get_api_key
from backend.services.pipeline import build_rag_index, default_data_paths

if __name__ == "__main__":
    api_key = get_api_key()
    if not api_key:
        raise SystemExit("OPENAI_API_KEY를 먼저 설정하세요.")
    paths = default_data_paths(include_documents=True, include_analyzed_sources=True)
    db, docs, chunks, used_paths = build_rag_index(paths, api_key=api_key)
    print(f"완료: files={len(used_paths)}, docs={len(docs)}, chunks={len(chunks)}")
