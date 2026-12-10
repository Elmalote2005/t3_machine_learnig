import telebot

# Token de tu bot de Telegram
TOKEN = '9265004439:AAE-JpmqABmXUmelVhyXYe_IxI2c1NV19Wc'
bot = telebot.TeleBot(TOKEN)

# Comando /start y /help
@bot.message_handler(commands=['start', 'help'])
def enviar_bienvenida(message):
    mensaje = """👋 ¡Hola! Bienvenido a tu Asistente ADSO 🤖

Estoy aquí para ayudarte con información sobre nuestros proyectos y servicios.
¿Qué te gustaría saber hoy?

Escribe cualquier pregunta y con gusto te responderé."""
    bot.reply_to(message, mensaje)

# Comando /proyectos
@bot.message_handler(commands=['proyectos'])
def mostrar_proyectos(message):
    mensaje = """📋 Nuestros proyectos:

🏠 Predicción de precios de viviendas
   - Análisis con Regresión Lineal

🩺 Diagnóstico Clínico con IA
   - Sistema de evaluación médica con Random Forest

🤖 Este asistente virtual
   - Chatbot de atención automática

¡Avísame si quieres saber más de alguno! 😊"""
    bot.reply_to(message, mensaje)

# Comando /info
@bot.message_handler(commands=['info'])
def mostrar_info(message):
    mensaje = """ℹ️ Información del Asistente ADSO

Este chatbot fue desarrollado como parte de los proyectos de aprendizaje del programa ADSO.
Versión: 1.0
Desarrollado con Python y Telebot 🐍"""
    bot.reply_to(message, mensaje)

# Cualquier otro mensaje
@bot.message_handler(func=lambda message: True)
def responder_texto(message):
    texto_recibido = message.text
    
    # Respuestas personalizadas según palabras clave
    texto_minuscula = texto_recibido.lower()
    
    if 'hola' in texto_minuscula or 'buenos dias' in texto_minuscula or 'buenas' in texto_minuscula:
        respuesta = "¡Hola! 😊 ¿Cómo estás? ¿En qué puedo ayudarte hoy?"
    elif 'gracias' in texto_minuscula:
        respuesta = "¡Con mucho gusto! 🤗 Si necesitas algo más, aquí estaré"
    elif 'adios' in texto_minuscula or 'chao' in texto_minuscula or 'hasta luego' in texto_minuscula:
        respuesta = "¡Hasta luego! 👋 Que tengas un excelente día. Vuelve pronto."
    elif 'proyecto' in texto_minuscula:
        respuesta = "Tenemos varios proyectos en desarrollo. Escribe /proyectos para ver la lista completa 📋"
    else:
        respuesta = f"""✅ ¡Mensaje recibido!

Escribiste: "{texto_recibido}"

Si tienes alguna duda, intenta con:
📌 /start - Iniciar conversación
📌 /proyectos - Ver nuestros proyectos
📌 /info - Información del bot"""
    
    bot.reply_to(message, respuesta)

if __name__ == '__main__':
    print("🤖 Iniciando el bot...")
    print("✅ Bot encendido y listo para responder")
    print("👉 Abre Telegram y busca: @ADSO_Chat_bot")
    bot.infinity_polling(timeout=15, long_polling_timeout=10)
