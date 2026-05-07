import telebot

TOKEN = "8365798732:AAGCPTFkV3bVI6lJJarm586FTCwtFkXxrhQ"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def handle_start(message):
    nama = message.from_user.first_name
    bot.reply_to(message, f"Halo {nama}! 👋\nBot kamu berhasil aktif!")

@bot.message_handler(commands=['help'])
def handle_help(message):
    bot.reply_to(message, "Perintah yang tersedia:\n/start - Mulai bot\n/help - Bantuan")

@bot.message_handler(func=lambda m: True)
def handle_pesan(message):
    bot.reply_to(message, f"Kamu bilang: {message.text}")

print("Bot berjalan...")
bot.polling()