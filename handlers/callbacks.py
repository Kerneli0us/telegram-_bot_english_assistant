from database import insert_definitions, select_definitions
from keyboards import (
    get_keyboard_for_words,
    get_keyboard_for_dict_words,
    get_keyboard_for_idioms,
    get_keyboard_for_scrolling,
)
from loader import bot
from services.oxford import (
    get_word_definitions_with_examples,
    get_idioms_defenitions_with_examples,
    get_definitions,
    get_phrasal_verbs_definitions,
)
from services.translator import translate_definitions
from utils.text import split_final_list


@bot.callback_query_handler(func=lambda callback: callback.data.startswith('call_button_word:'))
def callback_handler_words(callback):
    word = callback.data.split(':')[1]
    index = int(callback.data.split(':')[3])
    deflist = split_final_list(get_word_definitions_with_examples(word))
    number = len(deflist) - 1
    keyboard = get_keyboard_for_words(word=word, index=index, number=number)
    bot.edit_message_text(text=deflist[index], chat_id=callback.message.chat.id,
                          message_id=callback.message.message_id,
                          reply_markup=keyboard)


@bot.callback_query_handler(func=lambda callback: callback.data.startswith('call_button_dict_word:'))
def callback_handler_dict_words(callback):
    word = callback.data.split(':')[1]
    index = int(callback.data.split(':')[3])
    deflist = split_final_list(get_definitions(word))
    number = len(deflist) - 1
    keyboard = get_keyboard_for_dict_words(word=word, index=index, number=number)
    bot.edit_message_text(text=deflist[index], chat_id=callback.message.chat.id,
                          message_id=callback.message.message_id,
                          reply_markup=keyboard)


@bot.callback_query_handler(func=lambda callback: callback.data.startswith('call_button_idiom:'))
def callback_handler_idioms(callback):
    word = callback.data.split(':')[1]
    index = int(callback.data.split(':')[3])
    idmlist = split_final_list(get_idioms_defenitions_with_examples(word))
    number = len(idmlist) - 1
    keyboard = get_keyboard_for_idioms(word=word, index=index, number=number)
    bot.edit_message_text(text=idmlist[index], chat_id=callback.message.chat.id,
                          message_id=callback.message.message_id,
                          reply_markup=keyboard)


@bot.callback_query_handler(func=lambda callback: callback.data.startswith('call_translate'))
def handle_translation(callback):
    word = callback.data.split(':')[1]
    index = int(callback.data.split(':')[2])
    keyboard_state = str(callback.data.split(':')[3])
    if keyboard_state == 'keyboard_for_words':
        deflist = split_final_list(get_word_definitions_with_examples(word))
        text = translate_definitions(deflist=deflist, index=index)
        number = len(deflist) - 1
        keyboard = get_keyboard_for_words(word=word, index=index, number=number)
        bot.edit_message_text(text=text, chat_id=callback.message.chat.id,
                              message_id=callback.message.message_id,
                              reply_markup=keyboard)
    elif keyboard_state == 'keyboard_for_dict_words':
        deflist = get_definitions(word)
        text = translate_definitions(deflist=deflist, index=index)
        number = len(deflist) - 1
        keyboard = get_keyboard_for_dict_words(word=word, index=index, number=number)
        bot.edit_message_text(text=text, chat_id=callback.message.chat.id,
                              message_id=callback.message.message_id,
                              reply_markup=keyboard)
    elif keyboard_state == 'keyboard_for_idioms':
        idmlist = split_final_list(get_idioms_defenitions_with_examples(word))
        text = translate_definitions(deflist=idmlist, index=index)
        number = len(idmlist) - 1
        keyboard = get_keyboard_for_idioms(word=word, index=index, number=number)
        bot.edit_message_text(text=text, chat_id=callback.message.chat.id,
                              message_id=callback.message.message_id,
                              reply_markup=keyboard)
    elif keyboard_state == 'keyboard_for_phrasal_verb':
        lst = []
        phrase = str(callback.data.split(':')[1])
        text = get_phrasal_verbs_definitions(phrase)
        lst.append(text)
        translated_text = translate_definitions(lst, index=index)
        bot.edit_message_text(text=translated_text, chat_id=callback.message.chat.id,
                              message_id=callback.message.message_id,)


@bot.callback_query_handler(func=lambda callback: callback.data.startswith('call_add_to_dictionary'))
def add_to_dictionary(callback):
    word = callback.data.split(':')[1]
    index = int(callback.data.split(':')[3])
    user_id = callback.from_user.id
    deflist = get_definitions(word)
    def_text = deflist[index]
    insert_definitions(user_id=user_id, word=word, definitions=def_text)
    bot.send_message(chat_id=callback.message.chat.id, text='Ваше слово успешно добавлено в словарь!')


@bot.callback_query_handler(func=lambda callback: callback.data.startswith('call_button_scroll'))
def scroll_dictionary(callback):
    user_id = callback.from_user.id
    index = int(callback.data.split(':')[1])
    words = select_definitions(user_id)
    text = f'{words[index][0]} - {words[index][1]}'
    number = len(words) - 1
    keyboard = get_keyboard_for_scrolling(index=index, number=number)
    bot.edit_message_text(text=text, chat_id=callback.message.chat.id,
                          message_id=callback.message.message_id,
                          reply_markup=keyboard)
