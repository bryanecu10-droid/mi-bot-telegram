import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# Cargar variables de entorno
from dotenv import load_dotenv
load_dotenv()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Hola! Soy tu bot de señales de apuestas. Usa /senal para obtener una señal.')

async def senal(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text('Señal de apuesta: Apuesta por el equipo X a ganar.')

def main() -> None:
    # Usar variable de entorno para el token
    BOT_TOKEN = os.getenv('BOT_TOKEN')
    
    if not BOT_TOKEN:
        print("ERROR: No se encontró BOT_TOKEN")
        return
    
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("senal", senal))
    
    print("Bot iniciado! Ejecutándose 24/7...")
    application.run_polling()

if __name__ == '__main__':
    main()