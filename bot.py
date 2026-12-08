
import os
import telebot

TOKEN = os.getenv("TELEGRAM_TOKEN", "").strip()

if not TOKEN:
    raise ValueError("TELEGRAM_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "أهلاً بك في Furati 🚀\n\n"
        "البوت يعمل بنجاح!\n"
        "اختر زوج التداول قريباً."
    )

print("Furati bot is running...")

bot.infinity_polling(skip_pending=True)
