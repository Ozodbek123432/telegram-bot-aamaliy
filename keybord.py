from telebot import types


def channel_keyboard():
        markup = types.InlineKeyboardMarkup(row_width=1)
        markup.add(
            types.InlineKeyboardButton("📢 @hackerdeveloper01", url="https://t.me/hackerdeveloper01"),
            types.InlineKeyboardButton("✅ Obuna bo'ldim", callback_data="check_sub")
        )
        return markup

def admin_repl():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("Adminlarni tahrirlash", "Videolarni tahrirlash")
    markup.add("Kanallarni boshqarish")   # ← yangi

    markup.add("Ortga")

    return markup
def info():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    cod = types.KeyboardButton(text='krish')
    keyboard.add(cod)
    return keyboard

#-----------------------------------admin------------------------------------

def admin_reply():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    add_admin = types.KeyboardButton(text="adminlarni taxrisrlash")
    describe = types.KeyboardButton(text='videolarni taxrisrlash')
    keyboard.add(add_admin)
    keyboard.add(describe)
    return keyboard

def describe():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    add_movie = types.KeyboardButton(text="qo'shish")
    view = types.KeyboardButton(text="ko‘rish")
    back = types.KeyboardButton(text='Ortga')
    keyboard.add(add_movie,view)
    keyboard.add(back)
    return keyboard

def admin_adds():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    admin_list = types.KeyboardButton(text='adminlar')
    add_admin= types.KeyboardButton(text="admin qo'shish")
    admin_destroy = types.KeyboardButton(text='admin o‘chirish')
    back = types.KeyboardButton(text='Ortga')
    keyboard.add(admin_list,add_admin,admin_destroy)
    keyboard.add(back)
    return keyboard
def user_menu():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    cod = types.KeyboardButton(text='Cod')
    name = types.KeyboardButton(text='nom')
    offer = types.KeyboardButton(text='takilf')

    back = types.KeyboardButton(text='Ortga')
    keyboard.add(cod,name)
    keyboard.add(offer)
    keyboard.add(back)
    return keyboard
def post_cod():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    cod = types.KeyboardButton(text='Cod')
    keyboard.add(cod)
    return keyboard
#-----------------------------------------inline----------------------------------------------
def admin_adds_inline():
    keyboard = types.InlineKeyboardMarkup(row_width=1)  # 1 ustunda
    admin_list = types.InlineKeyboardButton(text='👥 Adminlar',callback_data='show_admins')
    add_admin = types.InlineKeyboardButton(text='➕ Admin qo\'shish',callback_data='add_admin')
    admin_destroy = types.InlineKeyboardButton(text='🗑️ Admin o\'chirish',callback_data='remove_admin')

    keyboard.add(admin_list, add_admin, admin_destroy)
    return keyboard