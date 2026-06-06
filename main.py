import telebot
from telebot import types
import requests

# البيانات الخاصة بك جاهزة ومحمية داخل الكود
TOKEN = '8749385576:AAH-0ItTbKwQabJBxGacnleUwle'
ADMIN_ID = 8475463170

bot = telebot.TeleBot(TOKEN)

def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    item1 = types.KeyboardButton("🌍 شراء رقم وهمي")
    item2 = types.KeyboardButton("💰 شحن الرصيد (روبل)")
    item3 = types.KeyboardButton("📦 طلباتي ونشاطي")
    item4 = types.KeyboardButton("📞 الدعم الفني")
    markup.add(item1, item2, item3, item4)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id, 
        "👋 أهلاً بك في بوت الأرقام التلقائي!\n\n🤖 هنا يمكنك شراء أرقام وهمية وتلقي كود التحقق مباشرة.", 
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda message: True)
def handle_messages(message):
    if message.text == "🌍 شراء رقم وهمي":
        markup = types.InlineKeyboardMarkup(row_width=2)
        btn1 = types.InlineKeyboardButton("🇷🇴 رومانيا", callback_data="buy_ro")
        btn2 = types.InlineKeyboardButton("🇯🇵 اليابان", callback_data="buy_jp")
        markup.add(btn1, btn2)
        bot.send_message(message.chat.id, "اختر الدولة التي تريد شراء رقم منها:", reply_markup=markup)
        
    elif message.text == "💰 شحن الرصيد (روبل)":
        bot.send_message(message.chat.id, "💳 لشحن حسابك بالروبل، يرجى التواصل مع الإدارة لتفعيل رصيدك تلقائياً.")
        
    elif message.text == "📞 الدعم الفني":
        bot.send_message(message.chat.id, "👤 للدعم والاستفسارات، تواصل مع الدعم الفني مباشرة: @Yu_787")

@bot.callback_query_handler(func=lambda call: True)
def callback_query(call):
    if call.data == "buy_ro":
        bot.answer_callback_query(call.id, "جاري تجهيز رقم روماني...")
        bot.send_message(call.message.chat.id, "⏳ جاري سحب الرقم وفحص كود التحقق الخاص بك...")
    elif call.data == "buy_jp":
        bot.answer_callback_query(call.id, "جاري تجهيز رقم ياباني...")
        bot.send_message(call.message.chat.id, "⏳ جاري سحب الرقم الياباني، يرجى الانتظار...")

print("البوت الاحترافي يعمل الآن...")
bot.infinity_polling()
