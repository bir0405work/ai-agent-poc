from pydantic_ai import Agent
from pydantic_ai.models.gemini import GeminiModel
from src.config.settings import get_settings

settings = get_settings()

model = GeminiModel(
    'gemini-1.5-flash',
    api_key=settings.GEMINI_API_KEY
)

agent = Agent(
    model,
    system_prompt="You are a helpful AI assistant.",
)
