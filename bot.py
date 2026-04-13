import os
import asyncio
from pathlib import Path
from telegram import Bot, Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.environ["BOT_TOKEN"]
GIFS_DIR = Path(__file__).parent / "gifs"

COMMAND_COOLDOWN = 3  # секунд между использованиями команды
MESSAGE_DELAY = 1     # секунд между отправкой сообщений

SEQUENCE = [
    ("text", "..."),
    ("text", "💀"),
    ("gif", "ants.gif"),
    ("gif", "homelander.gif"),
    ("gif", "morgan.gif"),
    ("gif", "jonah_hill.gif"),
]


_last_used: dict[int, float] = {}


async def prokast(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    now = asyncio.get_event_loop().time()
    last = _last_used.get(chat_id, 0)
    if now - last < COMMAND_COOLDOWN:
        return
    _last_used[chat_id] = now

    for i, (kind, value) in enumerate(SEQUENCE):
        if i > 0:
            await asyncio.sleep(MESSAGE_DELAY)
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
