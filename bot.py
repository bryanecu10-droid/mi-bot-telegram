from telegram.ext import Application, CommandHandler

async def start(update, context):
    await update.message.reply_text('Hola! Soy tu bot de señales de apuestas. Usa /senal para obtener una señal.')

async def senal(update, context):
    await update.message.reply_text('Señal de apuesta: Apuesta por el equipo X a ganar.')

def main():
    # Token DIRECTO - sin variables de entorno
    TOKEN = "8424998387:AAEC2SWituZSXA5w1e-Twcujfm5lRGB3FOI"
    
    # Crear la aplicación
    app = Application.builder().token(TOKEN).build()
    
    # Agregar comandos
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("senal", senal))
    
    print("🤖 Bot INICIADO correctamente!")
    print("📱 Ve a Telegram y escribe /start a tu bot")
    print("⏹️  Presiona Ctrl + C para detener")
    
    # Iniciar el bot
    app.run_polling()

if __name__ == '__main__':
    main()