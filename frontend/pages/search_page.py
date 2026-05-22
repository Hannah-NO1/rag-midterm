from __future__ import annotations

import streamlit as st

from backend.api.rag_controller import search
from backend.core.utils import truncate


def render_search_page(settings: dict):
    st.subheader("🔎 벡터 검색 테스트")
    q = st.text_input("검색 질문", value="멀티모달 RAG 구현 방식")
    if st.button("검색 실행"):
        if st.session_state.get("db") is None:
            st.warning("먼저 지식베이스를 생성하거나 불러오세요.")
            return
        results = search(st.session_state.db, q, k=settings["k"])
        for i, (doc, score) in enumerate(results, start=1):
            st.markdown(f"### {i}. score={score:.4f}")
            st.caption(f"source={doc.metadata.get('source', 'unknown')} / modality={doc.metadata.get('modality', 'text')}")
            st.write(truncate(doc.page_content, 1500))
