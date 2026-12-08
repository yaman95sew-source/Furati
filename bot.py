
import os
import telebot

TOKEN = os.getenv("TELEGRAM_TOKEN", "")

print("Token found:", bool(TOKEN))
print("Token length:", len(TOKEN))
print("Contains spaces:", any(c.isspace() for c in TOKEN))

TOKEN = TOKEN.strip()

if not TOKEN:
    raise ValueError("TELEGRAM_TOKEN is missing")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "أهلاً بك في Furati 🚀 البوت يعمل!")

print("Furati bot is running...")
bot.infinity_polling(skip_pending=True)
