from __future__ import annotations

import streamlit as st


def render_report_page():
    st.subheader("📝 보고서 작성용 설명")
    st.markdown(
        """
### 프로젝트 구조
본 프로젝트는 프론트엔드와 백엔드를 분리한 구조로 구현하였다. `frontend/` 폴더는 Streamlit 화면, 사이드바, 채팅 탭, 검색 테스트 탭을 담당하고, `backend/` 폴더는 문서 로더, 이미지 설명, 음성 전사, 웹 크롤링, FAISS 벡터DB, RAG 답변 생성 로직을 담당한다.

### RAG 파이프라인
PDF, TXT, Markdown, DOCX, CSV, JSON 파일은 텍스트 문서로 로드된다. 이미지는 Vision 모델로 설명문을 생성하고, 음성 파일은 Whisper STT로 전사문을 생성한다. 이후 모든 데이터는 LangChain Document 형식으로 통일되어 청크 분할, 임베딩, FAISS 저장 과정을 거친다.

### 차별점
단순 PDF RAG가 아니라 이미지, 음성, 웹 크롤링 데이터까지 하나의 지식베이스로 통합했다. 사용자는 Streamlit 화면에서 파일 업로드, 웹 수집, 벡터DB 생성, 채팅, 검색 근거 확인을 모두 수행할 수 있다.

### 배포
Streamlit Cloud에서는 루트의 `app.py`를 실행 파일로 지정하고, Secrets에 `OPENAI_API_KEY`를 등록하면 된다. 제출 링크는 전체 공개로 설정해야 한다.
        """
    )
