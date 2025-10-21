import telebot
from telebot import types

# 🔹 Твой токен
TOKEN = "8433609949:AAG3amrHptcP-eZe-soZAJWaiGAYMfw19t4"

# 🔹 Канал, на который нужно подписаться
MAIN_CHANNEL = "@smlvbzt"  # замени на свой username канала

# 🔹 Ссылка, которую бот выдаст после подписки
SECRET_LINK = "https://t.me/+ubt3bDYTx4k3ZTIy"  # замени на нужную ссылку

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(msg):
    user = msg.from_user
    text = (
        f"👋 Привет, {user.first_name}!\n\n"
        f"Киноның жалғасы көру үшін біздің каналға тіркеліңіз! 👇"
    )

    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("📢 Тіркелу!", url=f"https://t.me/{MAIN_CHANNEL.strip('@')}"),
        types.InlineKeyboardButton("✅ Тексеру!", callback_data="check_sub")
    )

    bot.send_message(msg.chat.id, text, reply_markup=markup)


@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def check_subscription(call):
    user_id = call.from_user.id
    try:
        member = bot.get_chat_member(MAIN_CHANNEL, user_id)
        if member.status in ['member', 'administrator', 'creator']:
            bot.answer_callback_query(call.id, "✅ Тіркелдіңіз!")
            bot.send_message(
                call.message.chat.id,
                f"🎉 Отлично! Сіздің сілтемеңіз:\n👉 {SECRET_LINK}"
            )
        else:
            bot.answer_callback_query(call.id, "🚫 Сіз тіркелмегенсіз!")
            bot.send_message(
                call.message.chat.id,
                f"⚠️ Каналға тіркел {MAIN_CHANNEL}, доступ ашу үшін!"
            )
    except Exception as e:
        bot.send_message(call.message.chat.id, f"⚠️ Ошибка: {e}")

print("✅ Бот проверки подписки запущен!")
bot.polling()
