from __future__ import annotations

import base64
import csv
import json
from pathlib import Path
from typing import Iterable

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from openai import OpenAI

from backend.core.config import CHUNK_OVERLAP, CHUNK_SIZE, IMAGE_EXTENSIONS, AUDIO_EXTENSIONS, TEXT_EXTENSIONS


def _meta(path: Path, modality: str) -> dict:
    return {"source": path.name, "path": str(path), "modality": modality}


def load_pdf(path: Path) -> list[Document]:
    from langchain_community.document_loaders import PyPDFLoader
    docs = PyPDFLoader(str(path)).load()
    for d in docs:
        d.metadata.update(_meta(path, "pdf"))
    return docs


def load_docx(path: Path) -> list[Document]:
    from langchain_community.document_loaders import Docx2txtLoader
    docs = Docx2txtLoader(str(path)).load()
    for d in docs:
        d.metadata.update(_meta(path, "docx"))
    return docs


def load_plain_text(path: Path) -> list[Document]:
    text = path.read_text(encoding="utf-8", errors="ignore")
    return [Document(page_content=text, metadata=_meta(path, path.suffix.lower().replace('.', '') or 'text'))]


def load_csv(path: Path) -> list[Document]:
    rows = []
    with path.open("r", encoding="utf-8", errors="ignore", newline="") as f:
        reader = csv.DictReader(f)
        for i, row in enumerate(reader, start=1):
            rows.append(f"Row {i}: " + json.dumps(row, ensure_ascii=False))
    return [Document(page_content="\n".join(rows), metadata=_meta(path, "csv"))]


def load_json(path: Path) -> list[Document]:
    data = json.loads(path.read_text(encoding="utf-8", errors="ignore"))
    text = json.dumps(data, ensure_ascii=False, indent=2)
    return [Document(page_content=text, metadata=_meta(path, "json"))]


def describe_image(path: Path, api_key: str, model: str) -> list[Document]:
    client = OpenAI(api_key=api_key)
    image_b64 = base64.b64encode(path.read_bytes()).decode("utf-8")
    ext = path.suffix.lower().replace(".", "") or "png"
    response = client.chat.completions.create(
        model=model,
        messages=[{
            "role": "user",
            "content": [
                {"type": "text", "text": "이 이미지를 RAG 검색에 사용할 수 있도록 한국어로 자세히 설명해줘. 보이는 텍스트, 객체, 화면 구성, 의미를 포함해줘."},
                {"type": "image_url", "image_url": {"url": f"data:image/{ext};base64,{image_b64}"}},
            ],
        }],
    )
    text = response.choices[0].message.content or ""
    return [Document(page_content=f"[이미지 파일: {path.name}]\n{text}", metadata=_meta(path, "image"))]


def transcribe_audio(path: Path, api_key: str, model: str) -> list[Document]:
    client = OpenAI(api_key=api_key)
    with path.open("rb") as f:
        transcript = client.audio.transcriptions.create(model=model, file=f)
    text = getattr(transcript, "text", "")
    return [Document(page_content=f"[음성 파일: {path.name}]\n{text}", metadata=_meta(path, "audio"))]


def load_one(path: Path, api_key: str | None = None, vision_model: str = "gpt-4o-mini", stt_model: str = "whisper-1") -> list[Document]:
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        return load_pdf(path)
    if suffix == ".docx":
        return load_docx(path)
    if suffix in {".txt", ".md"}:
        return load_plain_text(path)
    if suffix == ".csv":
        return load_csv(path)
    if suffix == ".json":
        return load_json(path)
    if suffix in IMAGE_EXTENSIONS:
        if not api_key:
            return [Document(page_content=f"이미지 파일 {path.name}: API 키가 없어 자동 설명을 생성하지 못했습니다.", metadata=_meta(path, "image"))]
        return describe_image(path, api_key, vision_model)
    if suffix in AUDIO_EXTENSIONS:
        if not api_key:
            return [Document(page_content=f"음성 파일 {path.name}: API 키가 없어 전사를 생성하지 못했습니다.", metadata=_meta(path, "audio"))]
        return transcribe_audio(path, api_key, stt_model)
    return []


def load_documents(paths: Iterable[Path], api_key: str | None = None, vision_model: str = "gpt-4o-mini", stt_model: str = "whisper-1") -> list[Document]:
    docs: list[Document] = []
    for path in paths:
        if path.is_file() and path.suffix.lower() in (TEXT_EXTENSIONS | IMAGE_EXTENSIONS | AUDIO_EXTENSIONS):
            docs.extend(load_one(path, api_key, vision_model, stt_model))
    return [d for d in docs if d.page_content and d.page_content.strip()]


def split_documents(docs: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    return splitter.split_documents(docs)
