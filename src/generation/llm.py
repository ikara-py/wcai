from langchain_google_genai import ChatGoogleGenerativeAI
from src.config.settings import get_settings


def get_llm() -> ChatGoogleGenerativeAI:
    settings = get_settings()
    
    llm = ChatGoogleGenerativeAI(
        model = get_settings().MODEL_NAME,
        google_api_key = settings.GOOGLE_API_KEY,
        # temperature = 0
    )
    
    return llm