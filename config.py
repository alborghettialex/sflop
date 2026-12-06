
import os
from zoneinfo import ZoneInfo
from dotenv import load_dotenv

load_dotenv()

# API configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

# Application configuration
TIMEZONE = os.getenv("TIMEZONE", "Europe/Rome")
TZ = ZoneInfo(TIMEZONE)

RSS_FEEDS = [
    url.strip()
    for url in os.getenv("RSS_FEEDS", "").split(";")
    if url.strip()
]

# News configuration
MAX_NEWS_PER_CATEGORY = 2
MAX_TOTAL_NEWS = 6

# Gemini configuration
MAX_OUTPUT_TOKENS = 2000
GEMINI_TEMPERATURE = 0.2

# Telegram configuration
TELEGRAM_MAX_LENGTH = 4000
