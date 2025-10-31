from telebot import types


def main_menu():
        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(types.InlineKeyboardButton('кошки', callback_data= 'menu_cats'))
        keyboard.add(types.InlineKeyboardButton('собаки', callback_data= 'menu_dogs'))
        return keyboard

def menu_cats():
        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(types.InlineKeyboardButton('сфинкс', callback_data= "sphinks"))
        keyboard.add(types.InlineKeyboardButton('мейнкун', callback_data="main_cun"))
        keyboard.add(types.InlineKeyboardButton('сиамская кошка', callback_data="siamskaya_cat"))
        keyboard.add(types.InlineKeyboardButton('русская голубая', callback_data="russian_blue_cat"))
        keyboard.add(types.InlineKeyboardButton("назад", callback_data = "back"))
        return keyboard

def menu_dogs():
        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(types.InlineKeyboardButton('овчарка', callback_data = "ovcharka"))
        keyboard.add(types.InlineKeyboardButton('шпиц', callback_data="shpitz"))
        keyboard.add(types.InlineKeyboardButton('бигль', callback_data="bigl"))
        keyboard.add(types.InlineKeyboardButton('назад', callback_data = "back"))
        return keyboard













