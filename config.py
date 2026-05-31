import os
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-4-6")
DATABASE_URL = os.getenv("DATABASE_URL", "")

AGENT_URLS = {
    "data_cleaning":        os.getenv("AGENT_CLEANING_URL",  "http://localhost:8001"),
    "customer_service":     os.getenv("AGENT_CUSTOMER_URL",  "http://localhost:8002"),
    "media_library_search": os.getenv("AGENT_MEDIA_URL",    "http://localhost:8003"),
    "social_media":         os.getenv("AGENT_SOCIAL_URL",   "http://localhost:8004"),
    "live_clip":            os.getenv("AGENT_CLIP_URL",     "http://localhost:8005"),
    "sales_training":       os.getenv("AGENT_TRAINING_URL", "http://localhost:8006"),
}


def get_llm():
    from langchain_anthropic import ChatAnthropic
    return ChatAnthropic(model=CLAUDE_MODEL, api_key=ANTHROPIC_API_KEY)
