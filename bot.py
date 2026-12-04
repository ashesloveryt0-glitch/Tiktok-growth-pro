
import os
import logging
import asyncio
import aiohttp

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("BOT_TOKEN", "").strip()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to TikTok Analytics Bot!\n\n"
        "Send /help to see commands.\n"
        "Send a public TikTok video link to analyze it."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - Start bot\n"
        "/help - Help\n\n"
        "Send a public TikTok video URL to try analysis."
    )

async def analyze(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text.strip()

    if "tiktok.com/" not in url:
        await update.message.reply_text("Please send a valid TikTok URL.")
        return

    await update.message.reply_text(
        "Video link received!\n\n"
        "For accurate views, likes and comments, "
        "connect an authorized TikTok data source. "
        "This bot does not generate fake engagement."
    )

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, analyze)
    )

    print("TikTok Analytics Bot is running...")
    app.run_polling()

if name == "main":
    main()
