from __future__ import annotations

import streamlit as st

from backend.api.rag_controller import (
    crawl_and_save,
    create_index,
    load_index,
    save_uploaded_streamlit_file,
)
from backend.core.config import APP_SUBTITLE, APP_TITLE, get_api_key
from frontend.components.sidebar import render_sidebar
from frontend.pages.chat_page import render_chat_page
from frontend.pages.data_page import render_data_page
from frontend.pages.search_page import render_search_page
from frontend.pages.report_page import render_report_page


def init_state():
    st.session_state.setdefault("db", None)
    st.session_state.setdefault("messages", [])
    st.session_state.setdefault("sources", [])
    st.session_state.setdefault("last_summary", "")


def render_app():
    st.set_page_config(page_title=APP_TITLE, page_icon="🤖", layout="wide")
    init_state()
    st.title("🤖 " + APP_TITLE)
    st.caption(APP_SUBTITLE)

    if not get_api_key():
        st.warning("OPENAI_API_KEY가 필요합니다. Streamlit Cloud Secrets 또는 환경변수에 등록하세요.")

    settings = render_sidebar()

    if settings["crawl_button"]:
        if not settings["crawl_url"]:
            st.warning("크롤링할 URL을 입력하세요.")
        else:
            with st.spinner("웹 페이지를 수집해 Markdown 파일로 저장하는 중..."):
                paths = crawl_and_save(settings["crawl_url"], max_pages=settings["max_pages"])
            st.success(f"크롤링 완료: {len(paths)}개 파일 저장")

    if settings["load_button"]:
        try:
            st.session_state.db = load_index()
            st.success("저장된 FAISS 벡터DB를 불러왔습니다.")
        except Exception as e:
            st.exception(e)

    if settings["build_button"]:
        try:
            uploaded_paths = []
            for uploaded_file in settings["uploaded_files"] or []:
                uploaded_paths.append(save_uploaded_streamlit_file(uploaded_file))
            with st.spinner("문서 로드 → 멀티모달 변환 → 청크 분할 → 임베딩 → FAISS 저장 중..."):
                db, docs, chunks, paths = create_index(
                    uploaded_paths=uploaded_paths,
                    include_documents=settings["include_documents"],
                    include_analyzed_sources=settings["include_analyzed_sources"],
                    include_crawled=settings["include_crawled"],
                    vision_model=settings["vision_model"],
                    stt_model=settings["stt_model"],
                )
            st.session_state.db = db
            st.session_state.sources = [p.name for p in paths]
            st.session_state.last_summary = (
                f"원본 파일 {len(paths)}개, LangChain Document {len(docs)}개, Chunk {len(chunks)}개를 생성했습니다."
            )
            st.success(st.session_state.last_summary)
        except Exception as e:
            st.exception(e)

    tab_chat, tab_data, tab_search, tab_report = st.tabs(["💬 챗봇", "📚 데이터", "🔎 검색", "📝 보고서"])
    with tab_chat:
        render_chat_page(settings)
    with tab_data:
        render_data_page()
    with tab_search:
        render_search_page(settings)
    with tab_report:
        render_report_page()
