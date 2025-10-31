from telebot import  TeleBot
from keyboard import main_menu, menu_cats, menu_dogs
from data import  ANIMALS


def register_handlers(bot: TeleBot):
    @bot.message_handler(commands = ['start'])
    def start(message):
        bot.send_message(message.chat.id, "добро пожаловать", reply_markup =main_menu())

    @bot.callback_query_handler(func=lambda call: True)
    def callback_handler(call):
        print(call)
        if call.data == 'menu_cats':
            bot.send_message(call.message.chat.id, 'кошки', reply_markup=menu_cats())
        elif call.data == 'menu_dogs':
            bot.send_message(call.message.chat.id, 'собаки', reply_markup=menu_dogs())
        elif call.data == 'back':
            bot.send_message(call.message.chat.id, 'добро пожаловать', reply_markup= main_menu())
        elif call.data in ANIMALS:
            bot.send_message(call.message.chat.id, ANIMALS[call.data], reply_markup=main_menu())














