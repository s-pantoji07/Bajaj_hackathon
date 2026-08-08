from langchain_groq import ChatGroq

from app.core.config import settings


def get_groq_llm():

    return ChatGroq(
        model=settings.GROQ_MODEL,
        temperature=0.2,
        api_key=settings.GROQ_API_KEY,
    )