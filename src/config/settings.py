import os
import certifi
from pathlib import Path
from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

os.environ.setdefault("SSL_CERT_FILE", certifi.where())

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is missing")

if not TAVILY_API_KEY:
    raise ValueError("TAVILY_API_KEY is missing")

# Currently, both RESEARCH_MODEL and READER_MODEL use the same model.
# Keeping them separate allows us to easily switch to different models
RESEARCH_MODEL = "gemini-3.5-flash-lite"
READER_MODEL = "gemini-3.5-flash-lite"
WRITER_MODEL = "gemini-3.5-flash-lite"
CRITIC_MODEL = "gemini-3.5-flash-lite"