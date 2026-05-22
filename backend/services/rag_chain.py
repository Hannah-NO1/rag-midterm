from __future__ import annotations

from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI

from backend.core.config import DEFAULT_CHAT_MODEL
from backend.core.prompts import ANSWER_PROMPT, QUERY_REWRITE_PROMPT, SYSTEM_PROMPT


def format_history(messages: list[dict]) -> str:
    lines = []
    for msg in messages[-8:]:
        role = msg.get("role", "user")
        content = msg.get("content", "")
        lines.append(f"{role}: {content}")
    return "\n".join(lines)


def rewrite_query(question: str, messages: list[dict], api_key: str, model: str = DEFAULT_CHAT_MODEL) -> str:
    if not messages:
        return question
    llm = ChatOpenAI(model=model, api_key=api_key, temperature=0)
    prompt = QUERY_REWRITE_PROMPT.format(history=format_history(messages), question=question)
    return llm.invoke(prompt).content.strip()


def answer_question(db: FAISS, question: str, api_key: str, model: str = DEFAULT_CHAT_MODEL, messages: list[dict] | None = None, k: int = 4, use_query_rewrite: bool = True):
    messages = messages or []
    search_query = rewrite_query(question, messages, api_key, model) if use_query_rewrite else question
    docs = db.similarity_search(search_query, k=k)
    context_parts = []
    for i, doc in enumerate(docs, start=1):
        src = doc.metadata.get("source", "unknown")
        modality = doc.metadata.get("modality", "text")
        context_parts.append(f"[근거 {i} | source={src} | modality={modality}]\n{doc.page_content}")
    context = "\n\n".join(context_parts)
    llm = ChatOpenAI(model=model, api_key=api_key, temperature=0.2)
    response = llm.invoke([
        ("system", SYSTEM_PROMPT),
        ("user", ANSWER_PROMPT.format(context=context, question=question)),
    ])
    return response.content, docs, search_query
