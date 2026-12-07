import telebot

TOKEN = "ضع_توكن_البوت_هنا"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "أهلاً بك في Furati 🚀\nاختر زوج التداول للبدء."
    )

bot.infinity_polling()
