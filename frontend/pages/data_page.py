from __future__ import annotations

import streamlit as st

from backend.core.config import ANALYZED_DIR, DOCUMENTS_DIR, CRAWLED_DIR, UPLOAD_DIR, VECTOR_DIR


def _list_files(path):
    if not path.exists():
        return []
    return sorted([p for p in path.rglob("*") if p.is_file()])


def render_data_page():
    st.subheader("📚 데이터 현황")
    cols = st.columns(4)
    folders = [
        ("기본 문서", DOCUMENTS_DIR),
        ("분석 자료", ANALYZED_DIR),
        ("업로드", UPLOAD_DIR),
        ("크롤링", CRAWLED_DIR),
    ]
    for col, (label, folder) in zip(cols, folders):
        files = _list_files(folder)
        col.metric(label, len(files))
        with col.expander("파일 보기"):
            for p in files[:80]:
                st.write(p.name)
            if len(files) > 80:
                st.caption(f"외 {len(files)-80}개")
    st.write("벡터DB 위치:", str(VECTOR_DIR))
    if st.session_state.get("last_summary"):
        st.markdown(st.session_state.last_summary)
