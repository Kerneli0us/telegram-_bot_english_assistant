from keyboards import (
    get_keyboard_for_words,
    get_keyboard_for_dict_words,
    get_keyboard_for_idioms,
    get_keyboard_for_phrasal_verb,
)
from config import OXFORD_BASE_URL
from database import select_state_values
from loader import bot
from services.grammar import correct_english_word, check_grammar
from services.oxford import (
    get_soup,
    get_part_of_speech,
    get_word_definitions_with_examples,
    get_idioms_defenitions_with_examples,
    get_definitions,
    find_phrasal_verbs,
    get_phrasal_verbs_definitions,
)
from utils.text import is_english, split_final_list


@bot.message_handler(func=lambda messsage: True)
def handle_states(message):
    user_id = message.from_user.id
    state = select_state_values(user_id)
    if state == 'definitions_with_examples':
        word = message.text.strip().lower()
        if is_english(word):
            if correct_english_word(word):
                bot.send_message(chat_id=message.chat.id, text=f'Выполняется поиск определений слова {correct_english_word(word).lower()}...')
                deflist = split_final_list(get_word_definitions_with_examples(correct_english_word(word).lower()))
                if deflist:
                    number = len(deflist) - 1
                    text = deflist[0]
                    keyboard = get_keyboard_for_words(word=correct_english_word(word).lower(), index=0, number=number)
                    bot.send_message(chat_id=message.chat.id, text=text, reply_markup=keyboard)
                else:
                    bot.send_message(chat_id=message.chat.id,text='Я не нашел никаких определений, содержащих твое слово 😕')
            else:
                bot.send_message(chat_id=message.chat.id, text='Я не нашёл такого слова 😕\nВозможно, есть опечатка. Попробуйте ещё раз или введите другое слово 👇')
        else:
            bot.send_message(chat_id=message.chat.id, text='Похоже, вы ввели не английское слово 😕 \nПожалуйста, используйте английский язык 🇬🇧 \nНапример:Apple, House, Sky')
    elif state == 'idiom_definitions_with_examples':
        word = message.text.strip().lower()
        if is_english(word):
            if correct_english_word(word):
                bot.send_message(chat_id=message.chat.id, text=f'Выполняется поиск идиом и устойчивых выражений слова {correct_english_word(word).lower()}...')
                idmlist = split_final_list(get_idioms_defenitions_with_examples(correct_english_word(word).lower()))
                if idmlist:
                    number = len(idmlist) - 1
                    text = idmlist[0]
                    keyboard = get_keyboard_for_idioms(word=correct_english_word(word).lower(), index=0, number=number)
                    bot.send_message(chat_id=message.chat.id, text=text, reply_markup=keyboard)
                else:
                    bot.send_message(chat_id=message.chat.id, text='Я не нашел никаких идиом или устойчивых выражений, содержащих твое слово 😕')
            else:
                bot.send_message(chat_id=message.chat.id,text='Я не нашёл такого слова 😕\nВозможно, есть опечатка. Попробуйте ещё раз или введите другое слово 👇')
        else:
            bot.send_message(chat_id=message.chat.id, text='Похоже, вы ввели не английское слово 😕 \nПожалуйста, используйте английский язык 🇬🇧 \nНапример:Apple, House, Sky')
    elif state == 'word_definitions':
        word = message.text.strip().lower()
        if is_english(word):
            if correct_english_word(word):
                bot.send_message(chat_id=message.chat.id, text=f'Выполняется поиск определений слова {correct_english_word(word).lower()}...')
                deflist = get_definitions(correct_english_word(word).lower())
                if deflist:
                    number = len(deflist) - 1
                    text = deflist[0]
                    keyboard = get_keyboard_for_dict_words(word=correct_english_word(word).lower(), index=0, number=number)
                    bot.send_message(chat_id=message.chat.id, text=text, reply_markup=keyboard)
                else:
                    bot.send_message(chat_id=message.chat.id,text='Я не нашел никаких определений, содержащих твое слово 😕')
            else:
                bot.send_message(chat_id=message.chat.id,text='Я не нашёл такого слова 😕\nВозможно, есть опечатка. Попробуйте ещё раз или введите другое слово 👇')
        else:
            bot.send_message(chat_id=message.chat.id,text='Похоже, вы ввели не английское слово 😕 \nПожалуйста, используйте английский язык 🇬🇧 \nНапример:  Apple, House, Sky')
    elif state == 'grammar_check':
        bot.send_message(chat_id=message.chat.id,text='Выполняется обработка текста...')
        result = ''
        result += 'Я исправил ошибки в тексте ✍️ \nНо иногда могу ошибаться, поэтому лучше перепроверить результат 🙂\n\n'
        text = (message.text)
        checked_text = check_grammar(text)
        result += checked_text
        bot.send_message(chat_id=message.chat.id, text=result)
    elif state == 'phrasal_verbs':
        bot.send_message(chat_id=message.chat.id, text='Выполняется посик фразовых глаголов...')
        phrase = message.text
        text = get_phrasal_verbs_definitions(phrase=phrase)
        if text:
            keyboard = get_keyboard_for_phrasal_verb(phrase=phrase)
            bot.send_message(chat_id=message.chat.id, text=text, reply_markup=keyboard)
        else:
            bot.send_message(chat_id=message.chat.id,text = 'Я не нашёл никаих фразовых глаголов 😕\nВозможно, есть опечатка. Попробуйте ещё раз или введите другой глагол 👇')
    elif state == 'phrasal_verbs_search':
        word = message.text.strip().lower()
        if is_english(word):
            if correct_english_word(word):
                bot.send_message(chat_id=message.chat.id,text=f'Выполняется поиск фразовых глаголов слова {correct_english_word(word).lower()}...')
                url = f'{OXFORD_BASE_URL}/{word}_1?q={word}'
                soup = get_soup(url)
                if get_part_of_speech(soup) == 'verb':
                    result = ''
                    result += 'Ниже фразовые глаголы, которые я смог найти 👇\n\n'
                    text = find_phrasal_verbs(correct_english_word(word).lower())
                    if text:
                        result += text
                        bot.send_message(chat_id=message.chat.id,text=result)
                    else:
                        bot.send_message(chat_id=message.chat.id, text='К сожалению я не нашел никаких фразовых глаголов, содержащих твое слово 😕\nСкорее всего их не существует, попробуй ввести другое слово 👇')
                else:
                    bot.send_message(chat_id=message.chat.id,text='Пожалуйста, введи глагол на английском языке 🇬🇧\nНапример: look, give')
            else:
                bot.send_message(chat_id=message.chat.id,text='Я не нашёл такого слова 😕\nВозможно, есть опечатка. Попробуйте ещё раз или введите другое слово')
        else:
            bot.send_message(chat_id=message.chat.id,text='Похоже, вы ввели не английское слово 😕 \nПожалуйста, используйте английский язык 🇬🇧')
