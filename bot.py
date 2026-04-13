import os
import asyncio
from pathlib import Path
from telegram import Bot, Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
GIFS_DIR = Path(__file__).parent / "gifs"

SEQUENCE = [
    ("text", "..."),
    ("text", "💀"),
    ("gif", "ants.gif"),
    ("gif", "homelander.gif"),
    ("gif", "morgan.gif"),
    ("gif", "jonah_hill.gif"),
]


async def prokast(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    for kind, value in SEQUENCE:
        if kind == "text":
            await context.bot.send_message(chat_id=chat_id, text=value)
        elif kind == "gif":
            with open(GIFS_DIR / value, "rb") as f:
                await context.bot.send_animation(chat_id=chat_id, animation=f)


def main() -> None:
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("prokast", prokast))
    app.run_polling()


if __name__ == "__main__":
    main()
