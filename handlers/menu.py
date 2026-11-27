from database import insert_state_values
from loader import bot


@bot.message_handler(func=lambda message: message.text == '📗 Определения с примерами')
def handle_definitions_with_examples(message):
    user_id = message.from_user.id
    insert_state_values(user_id=user_id, state='definitions_with_examples')
    bot.send_message(chat_id=message.chat.id, text='Напиши английское слово 👇\nЯ покажу значения и примеры использования')


@bot.message_handler(func=lambda message: message.text == '💬 Идиомы и устойчивые выражения')
def handle_idioms_definitions_with_examples(message):
    user_id = message.from_user.id
    insert_state_values(user_id=user_id, state='idiom_definitions_with_examples')
    bot.send_message(chat_id=message.chat.id, text='Введи слово 👇\nЯ найду идиомы и устойчивые выражения с ним')


@bot.message_handler(func=lambda message: message.text == '📘 Определения слов')
def handle_word_definitions(message):
    user_id = message.from_user.id
    insert_state_values(user_id=user_id, state='word_definitions')
    bot.send_message(chat_id=message.chat.id, text='Введи английское слово 👇\nЯ найду все его значения')


@bot.message_handler(func=lambda message: message.text == '✍️ Проверка грамматики и орфографии')
def handle_grammar_check(message):
    user_id = message.from_user.id
    insert_state_values(user_id=user_id, state='grammar_check')
    bot.send_message(chat_id=message.chat.id, text='Отправь текст на английском 👇\nЯ исправлю ошибки и улучшу его')


@bot.message_handler(func=lambda message: message.text == '🔤 Фразовые глаголы')
def handle_phrasal_verbs(message):
    user_id = message.from_user.id
    insert_state_values(user_id=user_id, state='phrasal_verbs')
    bot.send_message(chat_id=message.chat.id, text='Введи фразовый глагол (2 слова) 👇\nНапример: give up, look after')


@bot.message_handler(func=lambda message: message.text == '📄 Поиск фразовых глаголов')
def handle_phrasal_verbs_search(message):
    user_id = message.from_user.id
    insert_state_values(user_id=user_id, state='phrasal_verbs_search')
    bot.send_message(chat_id=message.chat.id, text='Введи глагол 👇\nЯ найду фразовые глаголы с ним')
