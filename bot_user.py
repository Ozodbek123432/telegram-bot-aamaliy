CHANNEL_ID = "@hackerdeveloper01"
import json
import os

#================================================================================================#
def cod(message, bot):
    text = message.text.strip()
    chat_id = message.chat.id

    if text == "cod":
        bot.send_message(chat_id, "📽 Kino kodini kiriting:")
        bot.register_next_step_handler(message, lambda msg: cod(msg, bot))
    elif text.isdigit():
        movie_id = int(text)
        movie = find_movie_by_id(movie_id)  # JSON dan topish
        if movie:
            try:
                bot.forward_message(
                    chat_id=chat_id,
                    from_chat_id=CHANNEL_ID,
                    message_id=movie['message_id']
                )
            except Exception as e:
                bot.send_message(chat_id, "❌ Xato: Kino topilmadi.")
        else:
            bot.send_message(chat_id, "❌ Bunday ID li kino yo'q.")

        # Qayta kod kiritishni so'rash
        bot.send_message(chat_id, "Yana kino kodini kiriting:")
        bot.register_next_step_handler(message, lambda msg: cod(msg, bot))
    else:
        bot.send_message(chat_id, "⚠️ Faqat 'cod' yoki raqam kiriting!")
        bot.register_next_step_handler(message, lambda msg: cod(msg, bot))
def find_movie_by_id(movie_id):
    if not os.path.exists('movies.json'):
        return None
    try:
        with open('movies.json', 'r', encoding='utf-8') as f:
            movies = json.load(f)
        for movie in movies:
            if movie['id'] == movie_id:
                return movie
    except Exception:
        pass
    return None
#================================================================================================#