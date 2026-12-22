import os
import random
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أرسل أي رسالة وسأعطيك رقماً عشوائياً من رقمين 🎲")

async def random_number(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = random.randint(10, 99)
    await update.message.reply_text(str(number))

app = Application.builder().token(os.environ["BOT_TOKEN"]).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, random_number))

app.run_polling()
