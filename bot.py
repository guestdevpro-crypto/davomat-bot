import telebot
from telebot import types
from datetime import datetime
import os
from openpyxl import Workbook, load_workbook

# ================= TOKEN =================
TOKEN = "8349098130:AAGuYl43JFPQDmrK5XKeB76C-Vf_BKen87Q"

bot = telebot.TeleBot(TOKEN)

EXCEL_FILE = "davomat.xlsx"
user_data = {}

VALID_CLASSES = ["8-A","8-B","9-A","9-B","10-A","10-B","11-A"]

# ================= INIT =================
def init_excel():
    if not os.path.exists(EXCEL_FILE):
        wb = Workbook()
        ws = wb.active
        ws.append(["Sana","Ism","Telefon","Sinf","Sabab"])
        wb.save(EXCEL_FILE)

init_excel()

# ================= START =================
@bot.message_handler(commands=['start'])
def start(message):
    user_data[message.chat.id] = {}
    bot.send_message(message.chat.id,"📝 Ism familiyangiz:")

# ================= NAME =================
@bot.message_handler(func=lambda m: m.chat.id in user_data and 'name' not in user_data[m.chat.id])
def get_name(message):
    user_data[message.chat.id]['name'] = message.text

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.add(types.KeyboardButton("📱 Telefon", request_contact=True))

    bot.send_message(message.chat.id,"📞 Telefon yuboring:",reply_markup=kb)

# ================= PHONE =================
@bot.message_handler(content_types=['contact'])
def phone(message):
    user_data[message.chat.id]['phone'] = message.contact.phone_number

    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for c in VALID_CLASSES:
        kb.add(c)

    bot.send_message(message.chat.id,"🏫 Sinfni tanlang:",reply_markup=kb)

# ================= CLASS =================
@bot.message_handler(func=lambda m: m.text in VALID_CLASSES)
def get_class(message):
    user_data[message.chat.id]['class'] = message.text
    bot.send_message(message.chat.id,"✍️ Sabab yozing:",reply_markup=types.ReplyKeyboardRemove())

# ================= REASON =================
@bot.message_handler(func=lambda m: m.chat.id in user_data and 'reason' not in user_data[m.chat.id])
def reason(message):

    data = user_data[message.chat.id]
    data['reason'] = message.text

    wb = load_workbook(EXCEL_FILE)
    ws = wb.active

    ws.append([
        datetime.now().strftime("%Y-%m-%d"),
        data['name'],
        data['phone'],
        data['class'],
        data['reason']
    ])

    wb.save(EXCEL_FILE)

    bot.send_message(message.chat.id,"✅ Yuborildi!")

# ================= RUN =================
print("Bot ishlayapti...")
bot.infinity_polling()