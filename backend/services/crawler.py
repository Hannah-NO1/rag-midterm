from __future__ import annotations

from collections import deque
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from langchain_core.documents import Document

from backend.core.config import CRAWLED_DIR
from backend.core.utils import safe_filename


def clean_text(html: str) -> tuple[str, list[str]]:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    title = soup.title.get_text(" ", strip=True) if soup.title else "web_page"
    text = soup.get_text("\n", strip=True)
    links = [a.get("href") for a in soup.find_all("a", href=True)]
    return f"# {title}\n\n{text}", links


def crawl_site(start_url: str, max_pages: int = 5, timeout: int = 10) -> list[Document]:
    domain = urlparse(start_url).netloc
    q = deque([start_url])
    visited: set[str] = set()
    docs: list[Document] = []
    headers = {"User-Agent": "midterm-rag-chatbot/1.0"}
    while q and len(docs) < max_pages:
        url = q.popleft()
        if url in visited:
            continue
        visited.add(url)
        try:
            res = requests.get(url, headers=headers, timeout=timeout)
            res.raise_for_status()
            if "text/html" not in res.headers.get("content-type", ""):
                continue
            text, links = clean_text(res.text)
            docs.append(Document(page_content=text, metadata={"source": url, "modality": "web"}))
            for link in links:
                absolute = urljoin(url, link)
                parsed = urlparse(absolute)
                if parsed.scheme in {"http", "https"} and parsed.netloc == domain and absolute not in visited:
                    q.append(absolute)
        except Exception:
            continue
    return docs


def save_crawled_documents(docs: list[Document], target_dir: Path = CRAWLED_DIR) -> list[Path]:
    target_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, doc in enumerate(docs, start=1):
        src = doc.metadata.get("source", f"page_{i}")
        name = safe_filename(urlparse(src).path.strip("/").replace("/", "_") or f"page_{i}") + ".md"
        path = target_dir / name
        path.write_text(f"<!-- source: {src} -->\n\n{doc.page_content}", encoding="utf-8")
        paths.append(path)
    return paths
