from telebot import TeleBot
from keybord import *  # fayl nomi to'g'ri ekanligiga ishonch hosil qiling
import bot_user
import json
import os

# ------------------------------------ TeleBot ---------------------------------------------

TOKEN = "8203806782:AAENlHUjOpa_QHg0Uq4iSxWwcH98GA3TU58"

TARGET_USERNAMES = ['Ergashev_Azim',]

CHANNEL_ID = "@hackerdeveloper01"

CHANNEL_USERNAME = "@hackerdeveloper01","@devdomclick"

MOVIES_FILE = 'movies.json'

bot = TeleBot(TOKEN)

with open('movies.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

USED_IDS = {item['id'] for item in data}

@bot.message_handler(commands=['start'])
def start(message):
    chat_id = message.chat.id
    username = message.from_user.username

    if username in TARGET_USERNAMES:
        # 👤 Admin
        bot.send_message(
            chat_id,
            "Hush kelibsiz, Admin!",
            reply_markup=admin_reply()
        )
        bot.register_next_step_handler(message, admin_menu)
        return
    else:
        user_id = message.from_user.id
        try:
            member = bot.get_chat_member(CHANNEL_USERNAME, user_id)
            if member.status in ['member', 'administrator', 'creator']:
                bot.send_message(message.chat.id, "✅ Siz ushbu kanalga obuna bo'ldingiz!")
                bot.send_message(
                    chat_id,
                    "👋 Assalomu alaykum!\n\n"
                    "🎬 *KINO BOT* ga xush kelibsiz!\n\n"
                    "Bu bot orqali siz istalgan kinoni:\n"
                    "🔍 Kod orqali topasiz\n"
                    "⚡ Tez va sifatli ko‘rasiz\n"
                    "📥 Yuklab olishingiz mumkin\n\n"
                    "🍿 Marhamat, kino kodini yuboring!",
                    parse_mode="Markdown", )
                bot.register_next_step_handler(message, lambda msg: bot_user.cod(msg, bot))
                return

            else:
                bot.send_message(message.chat.id, "❌ Siz ushbu kanalga obuna bo'lmagansiz.",reply_markup=channel_keyboard())
        except Exception as e:
            bot.send_message(message.chat.id, f"⚠️ Xato: {str(e)}")



# ------------------------------- Admin panel --------------------------------

def admin_menu(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "adminlarni taxrisrlash":
        bot.send_message(chat_id, "Adminlarni tahrirlash bo'limi", reply_markup=admin_adds())
        bot.register_next_step_handler(message, actions_admin)
        return

    elif text == "videolarni taxrisrlash":
        bot.send_message(chat_id, "Tahrirlash bo'limi", reply_markup=describe())
        bot.register_next_step_handler(message, admin_vido_buld)
        return

    else:
        bot.register_next_step_handler(message, admin_menu)


def admin_vido_buld(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "qo'shish":
        bot.send_message(chat_id, "Qoshishni istaysizmi")
        bot.register_next_step_handler(message, admin_vido_add)
        return

    elif text == "o'chrish":
        bot.send_message(chat_id, "O‘chirish bo‘limi (hozircha bo‘sh)")
        bot.register_next_step_handler(message, admin_vido_buld)
        return

    elif text == "ko‘rish":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ko‘rish bo‘limi")
        bot.register_next_step_handler(message, vidio_viwes)
        return

    elif text == "Ortga":
        bot.send_message(chat_id, "Asosiy menyuga qaytdingiz", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return

    else:
        bot.register_next_step_handler(message, admin_vido_buld)
        return



    #------------------------------------------video add ---------------------------------------------


def admin_vido_add(message):

    if message.text == "Ortga":
        chat_id = message.chat.id
        admin_menu(message)
        bot.send_message(chat_id, "Ortga qaytish",  reply_markup=admin_reply())
    chat_id = message.chat.id
    bot.send_message(chat_id, "🆔 Kino ID sini kiriting (raqam):",reply_markup=describe())
    bot.register_next_step_handler(message, vidio_id)
    return

def vidio_id(message):
    chat_id = message.chat.id
    text = message.text.strip()

    # 🔙 "Ortga" tugmasi
    if text == "Ortga":
        bot.send_message(chat_id, "📽️ Videolarni tahrirlash bo'limiga qaytdingiz.", reply_markup=describe())
        bot.register_next_step_handler(message, admin_vido_buld)
        return

    # 🔢 Faqat raqam tekshiruvi
    if not text.isdigit():
        bot.send_message(
            chat_id,
            "🆔 Faqat raqam kiriting!\n"
            "«Ortga» tugmasini bosing.",
            reply_markup=describe()
        )
        bot.register_next_step_handler(message, vidio_id)
        return

    new_id = int(text)

    # 🔄 ID dublikati tekshiruvi
    if new_id in USED_IDS:
        bot.send_message(
            chat_id,
            f"❌ ID {new_id} allaqachon mavjud!\n"
            "Iltimos, boshqa ID kiriting yoki «Ortga» tugmasini bosing.",
            reply_markup=describe()
        )
        bot.register_next_step_handler(message, vidio_id)
        return

    # ✅ Yangi ID — davom ettirish
    USED_IDS.add(new_id)
    movie_data = {'id': new_id}
    bot.send_message(chat_id, "🎬 Kino nomini kiriting:")


def vidio_id(message):
    chat_id = message.chat.id

    # Agar matn bo'lmasa (masalan rasm yuborsa) → e'tibor bermaymiz yoki xato beramiz
    if not message.text:
        bot.send_message(chat_id, "Matn kiriting yoki «Ortga» deb yozing.")
        bot.register_next_step_handler(message, vidio_id)
        return

    user_input = message.text.strip()

    # "Ortga" tugmasi tekshiruvi – eng birinchi!
    if user_input.lower() in ["ortga", "orqaga", "🔙 ortga"]:  # turli variantlar uchun
        bot.send_message(
            chat_id,
            "Videolarni tahrirlash bo'limiga qaytdingiz.",
            reply_markup=describe()  # yoki admin_vido_buld klaviaturasi
        )
        bot.register_next_step_handler(message, admin_vido_buld)  # yoki admin_menu
        return

    # Endi raqam tekshiruvi
    if not user_input.isdigit():
        bot.send_message(
            chat_id,
            "🆔 Faqat raqam kiriting!\n\nOrqaga qaytish uchun «Ortga» deb yozing.",
            reply_markup=describe()
        )
        bot.register_next_step_handler(message, vidio_id)
        return

    new_id = int(user_input)

    if new_id in USED_IDS:
        bot.send_message(
            chat_id,
            f"❌ ID {new_id} allaqachon mavjud!\n"
            "Iltimos, boshqa ID kiriting yoki «Ortga» deb yozing:",
            reply_markup=describe()
        )
        bot.register_next_step_handler(message, vidio_id)
        return
    USED_IDS.add(new_id)
    movie_data = {'id': new_id}

    bot.send_message(chat_id, "🎬 Kino nomini kiriting:")
    bot.register_next_step_handler(message, vido_name, movie_data)

def vido_name(message, movie_data):
    if message.text == "Ortga":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ortga qaytish", reply_markup=admin_reply())
        admin_menu(message)
        return
    else:
        chat_id = message.chat.id
        movie_data['title'] = message.text
        bot.send_message(chat_id, "📝 Kino haqida qisqacha tavsif kiriting:",reply_markup=describe())
        bot.register_next_step_handler(message, vidio_title, movie_data)
        return


def vidio_title(message, movie_data):
    if message.text == "Ortga":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ortga qaytish", reply_markup=admin_reply())
        admin_menu(message)
        return
    else:
        chat_id = message.chat.id
        movie_data['description'] = message.text
        bot.send_message(chat_id, "🎭 Kino janrini kiriting (masalan: Jangari, Drama):",reply_markup=describe())
        bot.register_next_step_handler(message, vidio_genre, movie_data)
        return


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
    return
    if message.text == "Ortga":
        chat_id = message.chat.id
        bot.send_message(chat_id, "Ortga qaytish", reply_markup=admin_reply())
        admin_menu(message)
        return





def save_movie(movie_data):
    """Kinoni JSON fayliga saqlash"""
    if os.path.exists(MOVIES_FILE):
        with open(MOVIES_FILE, 'r', encoding='utf-8') as f:
            movies = json.load(f)
    else:
        movies = []
    movies.append(movie_data)
    with open(MOVIES_FILE, 'w', encoding='utf-8') as f:
        json.dump(movies, f, ensure_ascii=False, indent=2)

def vidio_upload(message, movie_data):
    chat_id = message.chat.id

    # "Ortga" tugmasi
    if message.content_type == 'text' and message.text.strip() == "Ortga":
        bot.send_message(chat_id, "📽️ Videolarni tahrirlash bo'limiga qaytdingiz.", reply_markup=describe())
        bot.register_next_step_handler(message, admin_vido_buld)
        return

    # Video tekshiruvi
    if message.content_type == 'video':
        try:
            channel_caption = (
                f"🆔 ID: {movie_data['id']}\n"
                f"🎬 Kino nomi: {movie_data['title']}\n"
                f"🎭 Janr: {movie_data['genre']}\n"
                f"📝 Qisqa tarif: {movie_data['description']}\n\n"
                f"👉 @sizning_bot_username"
            )
            # Kanalga video yuborish
            sent_message = bot.send_video(CHANNEL_ID, message.video.file_id, caption=channel_caption)

            # 🔸 Muhim: Telegram bergan message_id ni saqlash
            movie_data['message_id'] = sent_message.message_id

            # 🔸 JSON fayliga saqlash
            save_movie(movie_data)

            bot.send_message(
                chat_id,
                f"✅ Kino qo'shildi! ID: {movie_data['id']}",
                reply_markup=describe()
            )
            bot.register_next_step_handler(message, admin_vido_buld)
            return

        except Exception as e:
            bot.send_message(chat_id, f"❌ Xato: {str(e)}")
            bot.register_next_step_handler(message, admin_vido_buld)
            return

    # Boshqa formatlar — xato
    bot.send_message(
        chat_id,
        "⚠️ Faqat video yuboring!\n"
        "Agar boshqa formatda bo'lsa, uni MP4 ga aylantirish uchun:\n"
        "https://video-converter.com"
    )
    bot.register_next_step_handler(message, vidio_upload, movie_data)



#----------------------------------------------------------------------------


def vidio_viwes(message):
    chat_id = message.chat.id
    if USED_IDS:
        ids_list = ", ".join(map(str, sorted(USED_IDS)))  # tartiblangan
        bot.send_message(chat_id, f"📁 kino ID lar:\n\n{ids_list}",reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return
    else:
        bot.send_message(chat_id, "❌ Hali hech qanday ID ishlatilmagan.",reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return



    #-----------------------------------------------------adimin sozmlari ---------------------------------------------------------



def actions_admin(message):
    chat_id = message.chat.id
    text = message.text.strip()

    if text == "adminlar":
        admin_list = "\n".join(f"@{u}" for u in TARGET_USERNAMES)
        bot.send_message(chat_id, f"✅ Joriy adminlar:\n\n{admin_list}")
        bot.register_next_step_handler(message, actions_admin)
        return

    elif text == "admin qo'shish":
        bot.send_message(chat_id, "Iltimos, yangi admin username'ini kiriting:")
        bot.register_next_step_handler(message, admin_add)

    elif text == "admin o‘chirish":
        bot.send_message(chat_id, "O‘chirmoqchi bo‘lgan admin username'ini kiriting:")
        bot.register_next_step_handler(message, admin_remove)
        return

    elif text == "Ortga":
        bot.send_message(chat_id, "Asosiy menyuga qaytdingiz", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return

    else:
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
        bot.send_message(chat_id, "Asosiy menyu ", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return

    actions_admin(message)


def admin_remove(message):
    chat_id = message.chat.id
    text = message.text.strip()

    # 🔙 "Ortga" tugmasi
    if text == "Ortga":
        bot.send_message(chat_id, "Asosiy menyuga qaytdingiz", reply_markup=admin_reply())
        bot.register_next_step_handler(message, admin_menu)
        return  # ⚠️ Shu yerda to'xtash kerak

    # 🧹 @ belgisini olib tashlash
    target = text.lstrip('@')

    if not target:
        bot.send_message(chat_id, "❌ Username kiriting.")
        bot.register_next_step_handler(message, admin_remove)
        return

    # 🗑️ Adminni o'chirish
    if target in TARGET_USERNAMES:
        TARGET_USERNAMES.remove(target)
        bot.send_message(chat_id, f"✅ @{target} o'chirildi!")
        admin_menu(message)
        return
    else:
        bot.send_message(chat_id, f"❌ @{target} topilmadi.")
        actions_admin(message)
        return

if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.polling(non_stop=True)