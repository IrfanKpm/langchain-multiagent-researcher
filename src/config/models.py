from langchain_google_genai import ChatGoogleGenerativeAI
from src.config.settings import GEMINI_API_KEY


def get_llm(model_name:str):
    return ChatGoogleGenerativeAI(
        model = model_name,
        google_api_key = GEMINI_API_KEY
    )
