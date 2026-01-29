import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Gugugaga Bot v1.0 Online! Rantai siap dijalankan.")

if __name__ == '__main__':
    # Token akan kita ambil dari environment variable Render nanti
    TOKEN = os.environ.get('TELEGRAM_TOKEN')
    
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    
    print("Bot sedang berjalan...")
    app.run_polling()