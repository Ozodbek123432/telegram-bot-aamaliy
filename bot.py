from email import message

from parser import *  # agar kerak bo'lmasa o'chirib qo'yish mumkin
from telebot import TeleBot, types
from keybord import *  # fayl nomi to'g'ri ekanligiga ishonch hosil qiling

# ------------------------------------ TeleBot ---------------------------------------------
TOKEN = "8461672342:AAH3PA2N-7w9dEcV6OXzM0GOG5RQpBk1kEw"
TARGET_USERNAMES = ['Ergashev_Azim', 'Dev_2077']
CHANNEL_ID = "@hackerdeveloper01"
# CURRENT_ID = 1
USED_IDS = set()

bot = TeleBot(TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    username = message.from_user.username

    if username in TARGET_USERNAMES:
        bot.send_message(
            chat_id,
            "Hush kelibsiz, Admin!",
            reply_markup=admin_reply()
        )
        bot.register_next_step_handler(message, admin_menu)
    else:
        bot.send_message(
            chat_id,
            "Assalomu alaykum!\nKino botimizga xush kelibsiz.\n"
            "Agar kod bilan topmoqchi bo'lsangiz «Kod» tugmasini bosing.",
            reply_markup=info()
        )
        bot.register_next_step_handler(message, cod)


def cod(message):
    chat_id = message.chat.id
    if message.text == "cod":
        bot.send_message(chat_id, "Raqamni kiriting:")


# ------------------------------- Admin panel --------------------------------

def admin_menu(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "adminlarni taxrisrlash":
        bot.send_message(chat_id, "Adminlarni tahrirlash bo'limi", reply_markup=admin_adds())
        bot.register_next_step_handler(message, actions_admin)

    elif text == "videolarni taxrisrlash":
        bot.send_message(chat_id, "Tahrirlash bo'limi", reply_markup=describe())
        bot.register_next_step_handler(message, admin_vido_buld)

    else:
        bot.send_message(chat_id, "Noma'lum buyruq.")
        bot.register_next_step_handler(message, admin_menu)


def admin_vido_buld(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "qo'shish":
        bot.send_message(chat_id, "Qoshishni istaysizmi")
        bot.register_next_step_handler(message, admin_vido_add)

    elif text == "o'chrish":
        bot.send_message(chat_id, "O‘chirish bo‘limi (hozircha bo‘sh)")
        bot.register_next_step_handler(message, admin_vido_buld)

    elif text == "ko‘rish":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ko‘rish bo‘limi")
        bot.register_next_step_handler(message, vidio_viwes)

    elif text == "Ortga":
        bot.send_message(chat_id, "Asosiy menyuga qaytdingiz", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)

    else:
        bot.send_message(chat_id, "Noma'lum buyruq.")
        bot.register_next_step_handler(message, admin_vido_buld)







#------------------------------------------video add ---------------------------------------------
# Global ID hisoblagich

def admin_vido_add(message):

    if message.text == "Ortga":
        chat_id = message.chat.id
        bot.register_next_step_handler(message, admin_menu)
        bot.send_message(chat_id, "Ortga qaytish",  reply_markup=admin_reply())
    chat_id = message.chat.id
    bot.send_message(chat_id, "🆔 Kino ID sini kiriting (raqam):",reply_markup=describe())
    bot.register_next_step_handler(message, vidio_id)


def vidio_id(message):
    chat_id = message.chat.id
    user_input = message.text.strip()
    if not user_input.isdigit():
        bot.send_message(chat_id, "🆔 Faqat raqam kiriting!\nortga qaytish uchun id kritib keyingi bilmga oting",reply_markup=describe())
        bot.register_next_step_handler(message, vidio_id)
        return

    new_id = int(user_input)

    if new_id in USED_IDS:
        bot.send_message(
            chat_id,
            f"❌ ID {new_id} allaqachon mavjud!\n"
            "Iltimos, boshqa ID kiriting:"
        )
        bot.register_next_step_handler(message, vidio_id)
        return

    else:
        USED_IDS.add(new_id)
        movie_data = {'id': new_id}
        bot.send_message(chat_id, "🎬 Kino nomini kiriting:")
        bot.register_next_step_handler(message, vido_name, movie_data)


def vido_name(message, movie_data):
    if message.text == "Ortga":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ortga qaytish", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
    else:
        chat_id = message.chat.id
        movie_data['title'] = message.text
        bot.send_message(chat_id, "📝 Kino haqida qisqacha tavsif kiriting:",reply_markup=describe())
        bot.register_next_step_handler(message, vidio_title, movie_data)


def vidio_title(message, movie_data):
    if message.text == "Ortga":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ortga qaytish", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
    else:
        chat_id = message.chat.id
        movie_data['description'] = message.text
        bot.send_message(chat_id, "🎭 Kino janrini kiriting (masalan: Jangari, Drama):",reply_markup=describe())
        bot.register_next_step_handler(message, vidio_genre, movie_data)


def vidio_genre(message, movie_data):
    chat_id = message.chat.id
    movie_data['genre'] = message.text

    summary = (
        f"✅ Ma'lumotlar to'plandi:\n\n"
        f"🆔 ID: {movie_data['id']}\n"
        f"🎬 Nomi: {movie_data['title']}\n"
        f"📝 Tavsif: {movie_data['description']}\n"
        f"🎭 Janr: {movie_data['genre']}"
    )
    bot.send_message(chat_id, summary)
    bot.send_message(chat_id, "📽 Endi videoni yuboring (faqat .mp4):")
    bot.register_next_step_handler(message, vidio_upload, movie_data)
    if message.text == "Ortga":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ortga qaytish", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)


def vidio_upload(message, movie_data):
    chat_id = message.chat.id

    if message.content_type != 'video':
        bot.send_message(
            chat_id,
            "⚠️ Faqat video yuboring!\n"
            "Agar boshqa formatda bo'lsa, uni MP4 ga aylantirish uchun:\n"
            "https://video-converter.com/uz"
        )
        bot.register_next_step_handler(message, vidio_upload, movie_data)
        return

    try:
        # 🔸 Kanalga yuborish (ID siz!)
        channel_caption = (
            f"🆔  ID: {movie_data['id']}\n"
            f"🎬  Kino nomi: {movie_data['title']}\n"
            f"🎭 Janr: {movie_data['genre']}\n"
            f"📝 qisqa tarif: {movie_data['description']}\n\n"
            f"👉 @sizning_bot_username"
        )
        bot.send_video('@hackerdeveloper01', message.video.file_id, caption=channel_caption)

        bot.send_message(chat_id, f"✅ Kino qo'shildi! ID: {movie_data['id']}\nortga qatish /start")

    except Exception as e:
        bot.send_message(chat_id, f"❌ Xato: {str(e)}")

#----------------------------------------------------------------------------



def vidio_viwes(message):
    chat_id = message.chat.id
    if USED_IDS:
        ids_list = ", ".join(map(str, sorted(USED_IDS)))  # tartiblangan
        bot.send_message(chat_id, f"📁 kino ID lar:\n\n{ids_list}")
        bot.register_next_step_handler(message, admin_menu)
    else:
        bot.send_message(chat_id, "❌ Hali hech qanday ID ishlatilmagan.",reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)



#-----------------------------------------------------adimin sozmlari ---------------------------------------------------------



def actions_admin(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "adminlar":
        admin_list = "\n".join(f"@{u}" for u in TARGET_USERNAMES)
        bot.send_message(chat_id, f"✅ Joriy adminlar:\n\n{admin_list}")
        bot.register_next_step_handler(message, actions_admin)

    elif text == "admin qo'shish":
        bot.send_message(chat_id, "Iltimos, yangi admin username'ini kiriting:")
        bot.register_next_step_handler(message, admin_add)

    elif text == "admin o‘chirish":
        bot.send_message(chat_id, "O‘chirmoqchi bo‘lgan admin username'ini kiriting:")
        bot.register_next_step_handler(message, admin_remove)

    elif text == "Ortga":
        bot.send_message(chat_id, "Asosiy menyuga qaytdingiz", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)

    else:
        bot.send_message(chat_id, "Noma'lum buyruq.")
        bot.register_next_step_handler(message, actions_admin)


def admin_add(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "Ortga":
        bot.send_message(chat_id, "Asosiy menyuga qaytdingiz", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return

    new_admin = text.lstrip('@')
    if not new_admin:
        bot.send_message(chat_id, "❌ Username bo'sh bo'lmasligi kerak.")
        bot.register_next_step_handler(message, admin_add)
        return

    if new_admin in TARGET_USERNAMES:
        bot.send_message(chat_id, f"⚠️ @{new_admin} allaqachon admin.")
    else:
        TARGET_USERNAMES.append(new_admin)
        bot.send_message(chat_id, f"✅ @{new_admin} qo'shildi!")

    actions_admin(message)


def admin_remove(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "Ortga":
        bot.send_message(chat_id, "Asosiy menyuga qaytdingiz", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return

    target = text.lstrip('@')
    if not target:
        bot.send_message(chat_id, "❌ Username kiriting.")
        bot.register_next_step_handler(message, admin_remove)
        return

    if target in TARGET_USERNAMES:
        TARGET_USERNAMES.remove(target)
        bot.send_message(chat_id, f"✅ @{target} o'chirildi!")
    else:
        bot.send_message(chat_id, f"❌ @{target} topilmadi.")

    actions_admin(message)

if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.polling(non_stop=True)