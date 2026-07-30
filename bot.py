import os
import asyncio
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def recibir_factura(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.photo:
        foto = update.message.photo[-1]
        archivo = await foto.get_file()

        ruta = "factura.jpg"
        await archivo.download_to_drive(ruta)

        with open("facturas.txt", "a", encoding="utf-8") as f:
            f.write("Nueva factura recibida\n")

        await update.message.reply_text(
            "✅ Factura guardada correctamente."
        )
    else:
        await update.message.reply_text(
            "📸 Envíame una foto de una factura."
        )

async def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, recibir_factura))

    print("Bot iniciado...")

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    while True:
        await asyncio.sleep(3600)

if __name__ == "__main__":
    asyncio.run(main())
