from telegram.ext import (
    Updater,
    CommandHandler,
    MessageHandler,
    Filters
)
from config import BOT_TOKEN
from handlers import voice_handler, list_cmd, delete_cmd
from scheduler import load_jobs

updater = Updater(BOT_TOKEN, use_context=True)
dp = updater.dispatcher

dp.add_handler(MessageHandler(Filters.voice, voice_handler))
dp.add_handler(CommandHandler("list", list_cmd))
dp.add_handler(CommandHandler("delete", delete_cmd))

load_jobs(updater.bot)

updater.start_polling()
updater.idle()
