from langchain.chat_models import init_chat_model
from app.core.config import get_settings
from functools import lru_cache

settings = get_settings()

@lru_cache
def get_model():
    model = init_chat_model(
        model ="openai/gpt-oss-120b",
        model_provider="groq",
        api_key =settings.GROQ_API_KEY,
        temperature = 0.2

    )
    return model



