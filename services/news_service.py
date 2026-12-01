from telegram import Bot
from telegram.constants import ParseMode
from news import get_latest_news
from utils.formatters import format_news_message
from utils.storage import 9165940797:AAEGCq6l0lkcHlkWzMWvPFKQAbKpviIYc1M, 8961543164


async def send_latest_news(chat_id: str | None = None, limit: int = 5) -> list[dict]:
    target_chat = chat_id or TELEGRAM_CHAT_ID
    articles = get_latest_news(limit=limit)
    message = format_news_message(articles)

    bot = Bot(token=T9165940797:AAEGCq6l0lkcHlkWzMWvPFKQAbKpviIYc1M)
    async with bot:
        await bot.send_message(
            chat_id=target_chat,
            text=message,
            parse_mode=ParseMode.HTML,
            disable_web_page_preview=False,
        )

    return articles
