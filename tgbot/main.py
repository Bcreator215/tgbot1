import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ==== CONFIG ====
TOKEN = "8417267038:AAHerPZ_JpLRSloLYvyKQCPyAxlCr-vF_aA"
ADMIN_ID = 7707737828  # Adminning Telegram ID’si

bot = telebot.TeleBot(TOKEN)

# Foydalanuvchi /start bosganda
@bot.message_handler(commands=['start'])
def start(message):
    user = message.from_user
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("👨‍💼 Admin bilan bog‘lanish", callback_data="connect_admin"))
    
    bot.send_message(
        message.chat.id,
        f"Salom, {user.first_name}! 😊\n"
        f"Sizning ID raqamingiz: `{user.id}`\n"
        f"Men siz bilan suhbatlashishim mumkin. Istasangiz, admin bilan bog‘laning 👇",
        parse_mode='Markdown',
        reply_markup=markup
    )

# Tugma bosilganda
@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "connect_admin":
        bot.send_message(call.message.chat.id, "✉️ Admin bilan yozish uchun xabaringizni yuboring:")
        bot.register_next_step_handler(call.message, user_to_admin)

# Foydalanuvchi admin bilan bog‘lanmoqchi bo‘lsa
def user_to_admin(message):
    user = message.from_user
    text = (
        f"📩 *Yangi xabar!*\n"
        f"👤 Ism: {user.first_name}\n"
        f"🆔 ID: `{user.id}`\n\n"
        f"✉️ Xabar:\n{message.text}"
    )
    bot.send_message(ADMIN_ID, text, parse_mode='Markdown')
    bot.send_message(message.chat.id, "✅ Xabaringiz admin’ga yuborildi. Javobni shu yerda olasiz.")

# Admin javob berishi uchun
@bot.message_handler(func=lambda message: message.chat.id == ADMIN_ID and message.reply_to_message)
def admin_reply(message):
    try:
        # Admin reply qilgan xabar ichidan foydalanuvchi ID sini olish
        lines = message.reply_to_message.text.split('\n')
        for line in lines:
            if line.startswith("🆔 ID:"):
                user_id = int(line.split('`')[1])
                break
        bot.send_message(user_id, f"💬 Admin javobi:\n{message.text}")
        bot.reply_to(message, "✅ Foydalanuvchiga yuborildi.")
    except Exception as e:
        bot.reply_to(message, f"❌ Xatolik: {e}")

# Barcha oddiy xabarlar uchun
@bot.message_handler(func=lambda message: True)
def chat_with_user(message):
    bot.send_message(message.chat.id, f"Siz yozdingiz: {message.text}")

# ==== BOTNI ISHGA TUSHURISH ====
print("Bot ishga tushdi...")
bot.polling(none_stop=True)
