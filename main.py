import telebot
from hanblers import  register_handlers

bot = telebot.TeleBot("8351004711:AAEs_lZ5qRZYU-7V8vQmap3hqD9Tcc9oAIQ")

register_handlers(bot)

bot.polling(none_stop = True)

















