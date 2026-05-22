from __future__ import annotations

import streamlit as st

from backend.api.rag_controller import ask
from frontend.components.source_cards import render_sources

SAMPLE_QUESTIONS = [
    "이미지와 음성 데이터는 어떤 방식으로 RAG에 들어가?",
    "보고서 5페이지 이상을 채우기 위한 목차를 만들어줘.",
]


def render_chat_page(settings: dict):
    st.subheader("💬 RAG 챗봇")
    if st.session_state.get("db") is None:
        st.info("왼쪽 사이드바에서 지식베이스를 생성하거나 저장된 벡터DB를 불러오세요.")

    cols = st.columns(2)
    for i, q in enumerate(SAMPLE_QUESTIONS):
        if cols[i % 2].button(q, key=f"sample_q_{i}", use_container_width=True):
            st.session_state.messages.append({"role": "user", "content": q})

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    question = st.chat_input("질문을 입력하세요")
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.markdown(question)

    if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
        if st.session_state.get("db") is None:
            with st.chat_message("assistant"):
                st.warning("먼저 지식베이스를 생성해 주세요.")
            return
        latest = st.session_state.messages[-1]["content"]
        with st.chat_message("assistant"):
            with st.spinner("관련 문서를 검색하고 근거 기반 답변을 생성하는 중..."):
                answer, docs, search_query = ask(
                    st.session_state.db,
                    latest,
                    model=settings["model_name"],
                    messages=st.session_state.messages[:-1],
                    k=settings["k"],
                    use_query_rewrite=settings["use_query_rewrite"],
                )
            st.caption(f"검색 질의: {search_query}")
            st.markdown(answer)
            render_sources(docs)
        st.session_state.messages.append({"role": "assistant", "content": answer})
