from parser import *
from telebot import TeleBot
from keybord import *

# ------------------------------------TeleBot---------------------------------------------
token = "8461672342:AAH3PA2N-7w9dEcV6OXzM0GOG5RQpBk1kEw"
TARGET_USERNAME = ['Ergashev_Azim','Dev_2077']
bot = TeleBot(token)

@bot.message_handler(commands=['start'])

def start(message):
    chat_id = message.chat.id
    username = message.from_user.username

    if username in TARGET_USERNAME:
        bot.send_message(chat_id,"Hush kleibsiz  admin",reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
    else:
        bot.send_message(chat_id,"asalomu aleykum Kino botmizga hush kelibsiz\nagar kod bilan topmqochi bolsangiz cod tugmasni bosing",reply_markup=info())
        bot.register_next_step_handler(message, cod)
def cod(message):
    chat_id = message.chat.id
    if message.text == "cod":
        bot.send_message(chat_id,"ranqani kirting")

#----------------------------------admin----------------------------------
def admin_menu(message):
    chat_id = message.chat.id
    if message.text == "describe":
        bot.send_message(chat_id, "taxrirlash",reply_markup=describe())
        bot.register_next_step_handler(message, admin_build)
    if message.text == "admin qoshish":
        bot.send_message(chat_id, "admin taxrilash bolimi", reply_markup=admin_adds())
        bot.register_next_step_handler(message, actions_admin)
def admin_build(message):
    chat_id = message.chat.id
    if message.text == "qoshish":
        bot.send_message(chat_id, "qoshish", )

    if message.text == "destroy":
        bot.send_message(chat_id, "destroy", )

    if message.text == "korish":
        bot.send_message(chat_id, "korish", )

def actions_admin(message):
    chat_id = message.chat.id

    if message.text == "adminlar":
        admin_list = "\n".join(f"@{username}" for username in TARGET_USERNAME)
        bot.send_message(chat_id, f"✅ Joriy adminlar:\n\n{admin_list}")

    if message.text == "adminqosh":
        bot.send_message(chat_id, f"iltimos admin username sini kirintg")
        bot.register_next_step_handler(message, admin_add)

    if message.text == "adminochrish":
        bot.send_message(chat_id, f"admini user nameni kirtin")
        bot.register_next_step_handler(message, save_new_admin)

def admin_add(message):
    chat_id = message.chat.id
    bot.send_message(chat_id, f"admin qoshildi: {message.text}")
    TARGET_USERNAME.append(message.text)

def save_new_admin(message):
    chat_id = message.chat.id

    if message.text in TARGET_USERNAME:
        TARGET_USERNAME.remove(message.text)
        bot.send_message(chat_id, f"malumot olib tashladi,{message.text}")
    else:
        bot.send_message(chat_id, f"bunday malumot yoq,{message.text}")

bot.polling(non_stop=True)