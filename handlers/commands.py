from telebot import types

from database import select_definitions, clear_definitions
from keyboards import get_keyboard_for_scrolling
from loader import bot


@bot.message_handler(commands=['start', 'help'])
def handle_start(message):
    IntroText = ("Привет! 👋\nЯ - твой помощник по изучению английского языка 🇬🇧"
                 "\n\nЯ помогу тебе быстро разобраться со словами, грамматикой и выражениями."
                 "\n\n📘 Определения слов\n— Найду значения английского слова\n— Покажу разные значения (если их несколько)"
                 "\n\n📗 Определения с примерами\n— Объясню слово\n— Приведу примеры использования"
                 "\n\n💬 Идиомы и устойчивые выражения\n— Найду идиомы со словом\n— Покажу значения и примеры"
                 "\n\n🔤 Фразовые глаголы\n— Найду значения (например: give up, go on)\n— Добавлю примеры"
                 "\n\n✍️ Проверка грамматики\n— Исправлю ошибки в тексте\n— Предложу правильный вариант"
                 "\n\n🌐 Перевод\n— Переведу определения и примеры на русский"
                 "\n\n📚 Личный словарь\n— Добавляй слова в словарь\n— Просматривай: /mydict\n— Очищай: /cleardict\n\n👇 Выбери функцию с помощью кнопок и начни!")
    Btn1Text = '📗 Определения с примерами'
    Btn2Text = '📘 Определения слов'
    Btn3Text = '💬 Идиомы и устойчивые выражения'
    Btn4Text = '✍️ Проверка грамматики и орфографии'
    Btn5Text = '🔤 Фразовые глаголы'
    Btn6Text = '📄 Поиск фразовых глаголов'
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    Btn1 = types.KeyboardButton(Btn1Text)
    Btn2 = types.KeyboardButton(Btn2Text)
    Btn3 = types.KeyboardButton(Btn3Text)
    Btn4 = types.KeyboardButton(Btn4Text)
    Btn5 = types.KeyboardButton(Btn5Text)
    Btn6 = types.KeyboardButton(Btn6Text)
    markup.add(Btn1)
    markup.add(Btn2)
    markup.add(Btn3)
    markup.row(Btn4)
    markup.row(Btn5)
    markup.row(Btn6)
    bot.send_message(message.chat.id, IntroText, reply_markup=markup)


@bot.message_handler(commands=['mydict'])
def send_definitions_from_dictionary(message):
    user_id = message.from_user.id
    index = 0
    words = select_definitions(user_id)
    number = len(words) - 1
    keyboard = get_keyboard_for_scrolling(index=index, number=number)
    if not words:
        bot.send_message(chat_id=message.chat.id, text='Словарь пуст, добавляйте слова в режиме определений слов 📘')
    else:
        text = f'{words[index][0]} - {words[index][1]}'
        bot.send_message(chat_id=message.chat.id, text=text, reply_markup=keyboard)


@bot.message_handler(commands=['cleardict'])
def clear_dictionary(message):
    user_id = message.from_user.id
    words = select_definitions(user_id)
    if not words:
        bot.send_message(chat_id=message.chat.id, text='Ваш словарь уже пуст')
    else:
        clear_definitions(user_id)
        bot.send_message(chat_id=message.chat.id, text='Ваш словарь был успешно почищен')
