from __future__ import annotations

from pathlib import Path

from backend.core.config import CRAWLED_DIR, UPLOAD_DIR, VECTOR_DIR, get_api_key
from backend.core.utils import save_bytes
from backend.services.crawler import crawl_site, save_crawled_documents
from backend.services.pipeline import build_rag_index, default_data_paths
from backend.services.rag_chain import answer_question
from backend.services.vector_store import load_vectorstore, vectorstore_exists, similarity_search


def save_uploaded_streamlit_file(uploaded_file) -> Path:
    return save_bytes(uploaded_file.getvalue(), UPLOAD_DIR, uploaded_file.name)


def crawl_and_save(url: str, max_pages: int = 5) -> list[Path]:
    docs = crawl_site(url, max_pages=max_pages)
    return save_crawled_documents(docs, CRAWLED_DIR)


def create_index(uploaded_paths: list[Path] | None = None, include_documents: bool = True, include_analyzed_sources: bool = True, include_crawled: bool = True, vision_model: str = "gpt-4o-mini", stt_model: str = "whisper-1"):
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY가 필요합니다.")
    paths = default_data_paths(include_documents, include_analyzed_sources)
    if include_crawled and CRAWLED_DIR.exists():
        paths.extend([p for p in CRAWLED_DIR.rglob("*") if p.is_file()])
    if uploaded_paths:
        paths.extend(uploaded_paths)
    return build_rag_index(paths, api_key=api_key, vision_model=vision_model, stt_model=stt_model)


def load_index():
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY가 필요합니다.")
    if not vectorstore_exists(VECTOR_DIR):
        raise FileNotFoundError("저장된 FAISS 벡터DB가 없습니다.")
    return load_vectorstore(api_key, VECTOR_DIR)


def ask(db, question: str, model: str, messages: list[dict], k: int, use_query_rewrite: bool):
    api_key = get_api_key()
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY가 필요합니다.")
    return answer_question(db, question, api_key=api_key, model=model, messages=messages, k=k, use_query_rewrite=use_query_rewrite)


def search(db, query: str, k: int):
    return similarity_search(db, query, k=k)
