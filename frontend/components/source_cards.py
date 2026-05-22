from __future__ import annotations

import streamlit as st

from backend.core.utils import truncate


def render_sources(docs):
    if not docs:
        st.info("표시할 근거 문서가 없습니다.")
        return
    for i, doc in enumerate(docs, start=1):
        source = doc.metadata.get("source", "unknown")
        modality = doc.metadata.get("modality", "text")
        with st.expander(f"근거 {i}: {source} / {modality}"):
            st.write(truncate(doc.page_content, 1800))
