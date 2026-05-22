from pathlib import Path
import os

from dotenv import load_dotenv


# ============================================================
# 1. 프로젝트 기본 경로
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = BASE_DIR / "data"
DOCUMENTS_DIR = DATA_DIR / "documents"
UPLOAD_DIR = DATA_DIR / "uploads"
CRAWLED_DIR = DATA_DIR / "crawled"
ANALYZED_DIR = DATA_DIR / "analyzed"

VECTOR_DIR = BASE_DIR / "vectorstore"
FAISS_INDEX_DIR = VECTOR_DIR / "faiss_index"

CONFIG_DIR = BASE_DIR / "configs"


# ============================================================
# 2. 폴더 자동 생성
# ============================================================

for directory in [
    DATA_DIR,
    DOCUMENTS_DIR,
    UPLOAD_DIR,
    CRAWLED_DIR,
    ANALYZED_DIR,
    VECTOR_DIR,
    FAISS_INDEX_DIR,
    CONFIG_DIR,
]:
    directory.mkdir(parents=True, exist_ok=True)


# ============================================================
# 3. 환경변수 로드
# ============================================================

ENV_PATH = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_PATH)


def get_api_key() -> str:
    """
    OpenAI API Key를 반환한다.
    우선순위:
    1. 환경변수 OPENAI_API_KEY
    2. .env 파일의 OPENAI_API_KEY
    """
    return os.getenv("OPENAI_API_KEY", "").strip()


# ============================================================
# 4. OpenAI / LangChain 모델 설정
# ============================================================

DEFAULT_CHAT_MODEL = "gpt-4o-mini"
DEFAULT_EMBEDDING_MODEL = "text-embedding-3-small"

TEMPERATURE = 0.2
MAX_TOKENS = 1200


# ============================================================
# 5. RAG 검색 설정
# ============================================================

CHUNK_SIZE = 900
CHUNK_OVERLAP = 150

RETRIEVER_K = 4
RETRIEVAL_K = RETRIEVER_K  # sidebar.py 호환용 이름
SEARCH_K = 4


# ============================================================
# 6. 지원 파일 확장자
# ============================================================

TEXT_EXTENSIONS = {
    ".txt",
    ".md",
    ".pdf",
    ".docx",
    ".csv",
    ".json",
    ".html",
    ".htm",
}

IMAGE_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".webp",
}

AUDIO_EXTENSIONS = {
    ".mp3",
    ".wav",
    ".m4a",
    ".mp4",
}

ALL_SUPPORTED_EXTENSIONS = (
    TEXT_EXTENSIONS | IMAGE_EXTENSIONS | AUDIO_EXTENSIONS
)


# ============================================================
# 7. Streamlit 화면 설정
# ============================================================

APP_TITLE = "나만의 멀티모달 RAG 챗봇"
APP_SUBTITLE = "PDF · 웹문서 · 이미지 · 음성 데이터를 활용한 LangChain 기반 RAG 시스템"

PAGE_ICON = "🤖"
LAYOUT = "wide"


# ============================================================
# 8. 크롤링 설정
# ============================================================

DEFAULT_CRAWL_DEPTH = 1
DEFAULT_MAX_PAGES = 10
REQUEST_TIMEOUT = 10


# ============================================================
# 9. 파일명 / 제출용 설정
# ============================================================

PROJECT_NAME = "김한나_중간고사_분리구조_RAG_패키지"
REPORT_FILENAME = "김한나_중간고사_보고서.pdf"
CODE_ZIP_FILENAME = "김한나_중간고사_코드.zip"


# ============================================================
# 10. 기타 설정
# ============================================================

ENCODING = "utf-8"