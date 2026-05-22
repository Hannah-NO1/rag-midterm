from __future__ import annotations

from pathlib import Path
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

from backend.core.config import DEFAULT_EMBEDDING_MODEL, VECTOR_DIR


def make_embeddings(api_key: str):
    return OpenAIEmbeddings(model=DEFAULT_EMBEDDING_MODEL, api_key=api_key)


def build_vectorstore(chunks: list[Document], api_key: str) -> FAISS:
    if not chunks:
        raise ValueError("벡터DB에 넣을 청크가 없습니다.")
    return FAISS.from_documents(chunks, make_embeddings(api_key))


def save_vectorstore(db: FAISS, path: Path = VECTOR_DIR) -> None:
    path.mkdir(parents=True, exist_ok=True)
    db.save_local(str(path))


def load_vectorstore(api_key: str, path: Path = VECTOR_DIR) -> FAISS:
    return FAISS.load_local(str(path), make_embeddings(api_key), allow_dangerous_deserialization=True)


def vectorstore_exists(path: Path = VECTOR_DIR) -> bool:
    return (path / "index.faiss").exists() and (path / "index.pkl").exists()


def similarity_search(db: FAISS, query: str, k: int = 4):
    return db.similarity_search_with_score(query, k=k)
