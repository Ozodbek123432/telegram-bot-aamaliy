from parser import *
from telebot import TeleBot
from keybord import*
#------------------------------------TeleBot---------------------------------------------
token = "8461672342:AAHywENLY__qpEdejFFm0CxofpMmd8gwcrA"
bot = TeleBot(token)

@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    bot.send_message(chat_id , "market bot saytiga hush kelibsiz bolimlarni tanlagn", reply_markup=info())
    user_name = message.from_user.id
    print(user_name)
    bot.register_next_step_handler(message, mavzular)
@bot.message_handler(content_types=['text'])
def mavzular(message):
    chat_id = message.chat.id
    if message.text == "asus":
        bot.send_message(chat_id, "bu kod ishladiasdfghjklllllllkjhgfdsasdfghjkljhgfdsa")
    if message.text == "samsung":
        bot.send_photo(chat_id, image)
        bot.send_message(chat_id, f"televizor kredid narhi:{product_credit}televezor nomi{product_name} televizor narhi:{product_price}")
        bot.send_message(chat_id, image,product_name,product_credit,product_price)

    if message.text == "orqaga aytish":
        bot.send_message(chat_id,"market bot saytiga hush kelibsiz bolimlarni tanlagn", reply_markup=info())
@bot.message_handler(content_types=['text'])
def javob(message):
    chat_id = message.chat.id
    bot.send_message(chat_id, "kodni ohiri")

bot.polling(non_stop=True)