import os
import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from flask import Flask, send_file

# SHU 3 TA QATORNI O'ZINGIZNIKIGA O'ZGARTIRING:
BOT_TOKEN = "9163145114:AAEGAeggSHggIzWQ1EDeBK41W69dI1ieGCM"
ADMIN_ID = 6402126933  # BU YERGA O'Z TELEGRAM ID RAQAMINGIZNI YOZING
KARTA_RAQAM = "5614 6834 0720 8420 (MANSUR TAGIEV)" # O'zingizning karta raqamingiz

WEBAPP_URL = os.environ.get("RENDER_EXTERNAL_URL", "https://google.com")

bot = telebot.TeleBot("9163145114:AAEGAeggSHggIzWQ1EDeBK41W69dI1ieGCM")
app = Flask(mening_muzeyim_3d)

paid_users = {6402126933}

@app.route('/')
def index():
    return send_file('index.html')

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    if user_id in paid_users:
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("🏛 3D Muzeyni ochish", web_app=WebAppInfo(url=WEBAPP_URL)))
        bot.send_message(message.chat.id, "Xush kelibsiz! Sizda cheksiz (bepul/faol) ruxsat bor. Quyidagi tugma orqali 3D muzeyingizni yasang:", reply_markup=markup)
    else:
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("💳 Obuna bo'lish (15 000 so'm / oy)", callback_data="pay"))
        bot.send_message(message.chat.id, "🏛 **3D Virtual Muzey** botiga xush kelibsiz!\n\nO'z rasmlaringizdan 3D muzey yaratish uchun oylik obuna narxi: **15 000 so'm**.", parse_mode="Markdown", reply_markup=markup)

@bot.callback_query_handler(func=lambda call: call.data == "pay")
def pay_info(call):
    bot.send_message(call.message.chat.id, f"To'lov qilish uchun ushbu kartaga **15 000 so'm** o'tkazing:\n\n💳 `{"5614 6834 0720 8420"}`\n\nTo'lov qilgach, **chek rasmini (skrinshotini)** shu botga yuboring!", parse_mode="Markdown")

@bot.message_handler(content_types=['photo'])
def handle_receipt(message):
    user_id = message.from_user.id
    if user_id == ADMIN_ID:6402126933
        return
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("✅ Tasdiqlash (Ruxsat berish)", callback_data=f"approve_{user_id}"))
    bot.forward_message(6402126933, message.chat.id, message.message_id)
    bot.send_message(6402126933, f"Yangi to'lov cheki! Foydalanuvchi ID: `{user_id}`", parse_mode="Markdown", reply_markup=markup)
    bot.send_message(message.chat.id, "⏳ Chekingiz adminga yuborildi. Tasdiqlangach sizga 3D muzey tugmasi ochiladi!")

@bot.callback_query_handler(func=lambda call: call.data.startswith("approve_"))
def approve_user(call):
    if call.from_user.id != ADMIN_ID:6402126933
        return
    target_id = int(call.data.split("_")[1])
    paid_users.add(target_id)
    bot.send_message(6402126933, f"✅ Foydalanuvchi ({target_id}) tasdiqlandi!")
    
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("🏛 3D Muzeyni ochish", web_app=WebAppInfo(url=WEBAPP_URL)))
    bot.send_message(target_id, "🎉 To'lovingiz tasdiqlandi! 1 oylik obuna faollashdi. Quyidagi tugmani bosing:", reply_markup=markup)

if __name__ == "__main__":
    import threading
    threading.Thread(target=lambda: bot.infinity_polling()).start()
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
  
