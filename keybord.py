from telebot import types

def info():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    tv = types.KeyboardButton(text='asus')
    vv = types.KeyboardButton(text='samsung')
    orqaga = types.KeyboardButton(text='orqaga aytish')

    keyboard.add(tv,vv)
    keyboard.add(orqaga)
    return keyboard