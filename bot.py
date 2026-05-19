import telebot
from telebot import types
from datetime import datetime
import os

TOKEN = os.environ.get("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

user_data = {}

# --- Клавиатура со ссылкой на профиль ---
def boss_link_markup():
    markup = types.InlineKeyboardMarkup()
    btn = types.InlineKeyboardButton(
        text="💬 Написать Боссу",
        url="https://t.me/sxslar"
    )
    markup.add(btn)
    return markup

# --- Главное меню ---
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=1)
    btn1 = types.KeyboardButton("ℹ️ О нас")
    btn2 = types.KeyboardButton("👔 Мой Босс")
    btn3 = types.KeyboardButton("🆘 Поддержка")
    btn4 = types.KeyboardButton("📝 Оставить заказ")
    markup.add(btn1, btn2, btn3, btn4)
    return markup

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        "👋 Привет! Я виртуальный ассистент.\nВыбери пункт меню:",
        reply_markup=main_menu()
    )

@bot.message_handler(commands=['menu'])
def show_menu(message):
    bot.send_message(message.chat.id, "📋 Главное меню:", reply_markup=main_menu())

@bot.message_handler(func=lambda m: m.text == "ℹ️ О нас")
def about(message):
    bot.send_message(
        message.chat.id,
        "🤖 Я занимаюсь приемом, сбором заказов и сортирую их для моего босса.\n"
        "👔 Я виртуальный ассистент, разве не видно по моему костюму?",
        reply_markup=boss_link_markup()
    )

@bot.message_handler(func=lambda m: m.text == "👔 Мой Босс")
def my_boss(message):
    bot.send_message(
        message.chat.id,
        "👑 @sxslar он мой босс, поэтому пиши по критически важным вопросам, спасибо 🙏",
        reply_markup=boss_link_markup()
    )

@bot.message_handler(func=lambda m: m.text == "🆘 Поддержка")
def support(message):
    bot.send_message(
        message.chat.id,
        "👥 В нашей мини-конторе имеется штат из 12 человек,\n"
        "любой освободившийся разработчик сразу же ответит на все ваши вопросы,\n"
        "а пока что довольствуйся мной 😄",
        reply_markup=boss_link_markup()
    )

@bot.message_handler(func=lambda m: m.text == "📝 Оставить заказ")
def start_order(message):
    user_data[message.chat.id] = {}
    msg = bot.send_message(message.chat.id, "📋 Как вас зовут?")
    bot.register_next_step_handler(msg, get_name)

def get_name(message):
    user_data[message.chat.id]['name'] = message.text
    msg = bot.send_message(message.chat.id, "📝 Опишите ваш заказ:")
    bot.register_next_step_handler(msg, get_description)

def get_description(message):
    user_data[message.chat.id]['description'] = message.text
    msg = bot.send_message(message.chat.id, "📞 Оставьте ваш @username:")
    bot.register_next_step_handler(msg, get_contact)

def get_contact(message):
    user_data[message.chat.id]['contact'] = message.text
    with open("orders.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{'='*40}\n")
        f.write(f"📅 Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n")
        f.write(f"🆔 ID: {message.chat.id}\n")
        f.write(f"👤 Имя: {user_data[message.chat.id]['name']}\n")
        f.write(f"📝 Заказ: {user_data[message.chat.id]['description']}\n")
        f.write(f"📞 Контакт: {user_data[message.chat.id]['contact']}\n")
    bot.send_message(
        message.chat.id,
        f"✅ Спасибо! Ваш заказ принят!\n\n"
        f"👤 Имя: {user_data[message.chat.id]['name']}\n"
        f"📝 Заказ: {user_data[message.chat.id]['description']}\n"
        f"📞 Контакт: {user_data[message.chat.id]['contact']}\n\n"
        f"⏳ Мы свяжемся с вами!",
        reply_markup=boss_link_markup()
    )
    del user_data[message.chat.id]

@bot.message_handler(func=lambda message: True)
def fallback(message):
    bot.send_message(
        message.chat.id,
        "🤔 Пожалуйста, воспользуйся кнопками меню.\nЕсли меню пропало — нажми /menu"
    )

print("🚀 Бот запущен и работает!")
bot.infinity_polling()