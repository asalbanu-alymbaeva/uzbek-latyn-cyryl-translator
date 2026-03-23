import telebot
from transliterate import to_latin, to_cyrillic

TOKEN = "8795719315:AAG_qvzrEE88pGTfljgVMwP3VcRyrZZkNp0"
bot = telebot.TeleBot(TOKEN, parse_mode=None)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "Assalomu alaykum, xush kelibsiz!\nMatn kiriting:")


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    msg = message.text
    if msg.isascii():
        msg = to_cyrillic(msg)
    else:
        msg = to_latin(msg)
    bot.reply_to(message, msg)

bot.polling()
