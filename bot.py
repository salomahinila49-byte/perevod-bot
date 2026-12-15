import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from deep_translator import GoogleTranslator

BOT_TOKEN = os.environ.get("BOT_TOKEN", "9050313948:AAHJwZ3BZ_N5PAGD3_K8vJsIhQa_owk08LY")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

translator = GoogleTranslator(source="uk", target="ru")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Отправьте текст на украинском — переведу на русский.")

async def translate_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if not text or not text.strip():
        return
    if len(text) > 5000:
        await update.message.reply_text("Текст слишком длинный, разбейте на части.")
        return
    try:
        translated = translator.translate(text)
        await update.message.reply_text(translated)
    except Exception as e:
        logger.error(f"Ошибка перевода: {e}")
        await update.message.reply_text("Перевод не удался, попробуйте ещё раз.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, translate_message))
    logger.info("Бот запущен...")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
