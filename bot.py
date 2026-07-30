import os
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

app = Application.builder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.ALL, recibir_factura)
)

print("Bot iniciado...")

app.run_polling()
