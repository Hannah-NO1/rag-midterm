from __future__ import annotations

import streamlit as st

from backend.core.config import ALL_SUPPORTED_EXTENSIONS, DEFAULT_CHAT_MODEL, RETRIEVAL_K


def render_sidebar():
    with st.sidebar:
        st.header("⚙️ 설정")
        model_name = st.selectbox("답변 모델", ["gpt-4o-mini", "gpt-4o"], index=0)
        vision_model = st.selectbox("이미지 설명 모델", ["gpt-4o-mini", "gpt-4o"], index=0)
        stt_model = st.selectbox("음성 전사 모델", ["whisper-1"], index=0)
        k = st.slider("검색 문서 수 K", 2, 10, RETRIEVAL_K)
        use_query_rewrite = st.checkbox("대화 맥락 기반 검색 질의 재작성", value=True)

        st.divider()
        st.subheader("📦 기본 데이터")
        include_documents = st.checkbox("data/documents PDF 사용", value=True)
        include_analyzed_sources = st.checkbox("data/analyzed_sources 분석 자료 사용", value=True)
        include_crawled = st.checkbox("data/crawled 웹 크롤링 자료 사용", value=True)

        st.divider()
        st.subheader("📎 파일 업로드")
        uploaded_files = st.file_uploader(
            "PDF/TXT/MD/DOCX/CSV/JSON + 이미지 + 음성",
            type=[ext.replace(".", "") for ext in sorted(ALL_SUPPORTED_EXTENSIONS)],
            accept_multiple_files=True,
        )

        st.divider()
        st.subheader("🌐 웹 크롤링")
        crawl_url = st.text_input("URL", placeholder="https://example.com")
        max_pages = st.number_input("최대 페이지 수", min_value=1, max_value=20, value=5)
        crawl_button = st.button("웹 페이지 수집", use_container_width=True)

        st.divider()
        build_button = st.button("📚 지식베이스 새로 생성", type="primary", use_container_width=True)
        load_button = st.button("💾 저장된 벡터DB 불러오기", use_container_width=True)

    return {
        "model_name": model_name,
        "vision_model": vision_model,
        "stt_model": stt_model,
        "k": k,
        "use_query_rewrite": use_query_rewrite,
        "include_documents": include_documents,
        "include_analyzed_sources": include_analyzed_sources,
        "include_crawled": include_crawled,
        "uploaded_files": uploaded_files,
        "crawl_url": crawl_url,
        "max_pages": int(max_pages),
        "crawl_button": crawl_button,
        "build_button": build_button,
        "load_button": load_button,
    }
