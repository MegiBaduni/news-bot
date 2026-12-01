import asyncio
from google import genai
from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)
from news import get_latest_news
from utils.formatters import format_news_message
from utils.storage import (
    GEMINI_API_KEY,
    TELEGRAM_BOT_TOKEN,
    filter_new_articles,
    mark_articles_as_sent,
)

ai_client = genai.Client(api_key=GEMINI_API_KEY)
MODEL_NAME = "gemini-3.8-flash"


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Pershendetje! Dergo /news per lajmet e fundit, ose me shkruaj cfaredo pyetjeje qe ke."
    )


async def news_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Po marr lajmet e fundit...")
    articles = get_latest_news(limit=5)
    new_articles = filter_new_articles(articles)

    if not new_articles:
        await update.message.reply_text("Nuk ka lajme te reja te paderguara.")
        return

    text = format_news_message(new_articles)
    await update.message.reply_text(text, parse_mode="HTML")
    mark_articles_as_sent(new_articles)


async def generate_with_retry(prompt: str) -> str:
    last_error = None
    for attempt in range(3):
        try:
            response = ai_client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
            )
            if response.text:
                return response.text
        except Exception as exc:
            last_error = exc
            err_str = str(exc)
            if "503" in err_str or "UNAVAILABLE" in err_str or "429" in err_str:
                await asyncio.sleep(2 * (attempt + 1))
                continue
            break
    return f"AI ka ngarkese te momentit, provoje perseri pas pak sekondash. ({last_error})"


async def handle_ai_chat(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_text = update.message.text
    if not user_text:
        return

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id, action=ChatAction.TYPING
    )

    reply = await generate_with_retry(user_text)

    for i in range(0, len(reply), 4000):
        await update.message.reply_text(reply[i : i + 4000])


def run_polling() -> None:
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("news", news_command))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_ai_chat))
    print("Boti me AI eshte aktiv... Shtyp Ctrl+C ne terminal per ta ndalur.")
    app.run_polling()


if __name__ == "__main__":
    run_polling()
