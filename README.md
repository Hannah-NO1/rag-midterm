# 김한나 중간고사 RAG 챗봇 프로젝트

LangChain을 활용하여 PDF, 텍스트, 이미지, 음성, 웹 크롤링 데이터를 검색 가능한 지식베이스로 만들고 Streamlit Cloud에 배포할 수 있는 RAG 챗봇입니다.

## 폴더 구조

```text
.
├── app.py                         # Streamlit Cloud 실행 진입점
├── frontend/                      # 화면/탭/컴포넌트
│   ├── streamlit_app.py
│   ├── components/
│   │   ├── sidebar.py
│   │   └── source_cards.py
│   └── pages/
│       ├── chat_page.py
│       ├── data_page.py
│       ├── search_page.py
│       └── report_page.py
├── backend/                       # RAG 백엔드 로직
│   ├── core/                      # 설정, 프롬프트, 유틸
│   ├── services/                  # 로더, 크롤러, 벡터DB, 체인, 파이프라인
│   └── api/                       # 프론트엔드와 백엔드 연결 계층
├── data/                          # PDF, 분석자료, 업로드, 크롤링 결과
├── scripts/                       # CLI 실행/테스트 스크립트
├── configs/                       # 설정 예시
└── .streamlit/                    # Streamlit 설정 및 secrets 예시
```

## 실행 방법

```bash
pip install -r requirements.txt
streamlit run app.py
```

로컬 실행 전 환경변수 또는 Streamlit secrets에 `OPENAI_API_KEY`를 등록하세요.

## 구현 기능

- PDF, TXT, Markdown, DOCX, CSV, JSON 문서 로딩
- 이미지 파일을 Vision 모델로 설명문 변환
- 음성 파일을 Whisper STT로 전사문 변환
- 웹 URL 크롤링 후 Markdown 저장
- LangChain Document 통합 및 청크 분할
- OpenAI Embedding + FAISS 벡터DB 저장/불러오기
- 대화 맥락 기반 검색 질의 재작성
- 근거 문서 확인 가능한 Streamlit 챗봇 UI
- 검색 테스트 및 보고서 작성용 설명 탭

## 제출 안내

- 소스코드 ZIP: 이 폴더 전체를 압축하여 제출
- Streamlit Cloud 링크: 전체 공개로 제출
- 보고서 PDF: `data/documents/`에 포함된 보고서를 바탕으로 수정 가능
