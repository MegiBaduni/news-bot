import json
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"
load_dotenv(dotenv_path=ENV_PATH, override=True)

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "").strip()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

if not TELEGRAM_BOT_TOKEN or TELEGRAM_BOT_TOKEN == "VENDOS_TOKEN_KETU":
    raise ValueError("Mungon TELEGRAM_BOT_TOKEN i vlefshem ne file-in .env")

if not TELEGRAM_CHAT_ID or TELEGRAM_CHAT_ID == "VENDOS_CHAT_ID_KETU":
    raise ValueError("Mungon TELEGRAM_CHAT_ID i vlefshem ne file-in .env")

if not GEMINI_API_KEY or GEMINI_API_KEY == "vendos_api_key_e_gemini_ketu":
    raise ValueError("Mungon GEMINI_API_KEY i vlefshem ne file-in .env")

STORAGE_FILE = BASE_DIR / "sent_news.json"


def load_sent_links() -> set[str]:
    if not STORAGE_FILE.exists():
        return set()
    try:
        data = json.loads(STORAGE_FILE.read_text(encoding="utf-8"))
        return set(data.get("sent_links", []))
    except (json.JSONDecodeError, OSError):
        return set()


def save_sent_links(links: set[str]) -> None:
    payload = {"sent_links": sorted(links)}
    STORAGE_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def filter_new_articles(articles: list[dict]) -> list[dict]:
    sent = load_sent_links()
    return [a for a in articles if a.get("link") and a["link"] not in sent]


def mark_articles_as_sent(articles: list[dict]) -> None:
    sent = load_sent_links()
    for a in articles:
        if a.get("link"):
            sent.add(a["link"])
    save_sent_links(sent)
