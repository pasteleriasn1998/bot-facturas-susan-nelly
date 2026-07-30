import os
import asyncio
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def recibir_factura(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        await update.message.reply_text(
            "✅ Factura recibida. Estoy procesando la imagen..."
        )
    else:
        await update.message.reply_text(
            "📸 Envíame una foto de una factura."
        )

async def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(
        MessageHandler(filters.ALL, recibir_factura)
    )

    print("Bot iniciado...")

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    # Mantener vivo el bot
    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(main())
