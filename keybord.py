from telebot import types

def info():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    cod = types.KeyboardButton(text='cod')
    keyboard.add(cod)
    return keyboard
#-----------------------------------admin------------------------------------
def admin_reply():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    add_admin = types.KeyboardButton(text='admin qoshish')
    describe = types.KeyboardButton(text='describe')
    keyboard.add(add_admin)
    keyboard.add(describe)
    return keyboard

                #||#
def describe():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    add_movie = types.KeyboardButton(text='qoshish')
    destroy = types.KeyboardButton(text='destroy')
    view = types.KeyboardButton(text='korish')
    keyboard.add(add_movie,destroy,view)
    return keyboard

def admin_adds():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    admin_list = types.KeyboardButton(text='adminlar')
    add_admin= types.KeyboardButton(text='adminqosh')
    admin_destroy = types.KeyboardButton(text='adminochrish')
    keyboard.add(admin_list,add_admin,admin_destroy)
    return keyboard