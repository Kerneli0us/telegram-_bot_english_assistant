from telebot import types


def get_keyboard_for_words(word: str, index: int, number: int) -> types.InlineKeyboardMarkup:
    keyboard = types.InlineKeyboardMarkup()
    button_translate = types.InlineKeyboardButton('🌐 Перевод',callback_data=f'call_translate:{word}:{index}:keyboard_for_words')
    buttons = []
    if index > 0:
        button_left = types.InlineKeyboardButton('⬅️', callback_data=f'call_button_word:{word}:def_page:{index - 1}')
        buttons.append(button_left)
    if index < number:
        button_right = types.InlineKeyboardButton('➡️', callback_data=f'call_button_word:{word}:def_page:{index + 1}')
        buttons.append(button_right)
    keyboard.add(*buttons)
    keyboard.add(button_translate)
    return keyboard


def get_keyboard_for_dict_words(word: str, index: int, number: int) -> types.InlineKeyboardMarkup:
    keyboard = types.InlineKeyboardMarkup()
    button_translate = types.InlineKeyboardButton('🌐 Перевод',
                                                  callback_data=f'call_translate:{word}:{index}:keyboard_for_dict_words')
    button_add_to_dictionary = types.InlineKeyboardButton('Добавить в словарь 📖',
                                                          callback_data=f'call_add_to_dictionary:{word}:def_page:{index}')
    buttons = []
    if index > 0:
        button_left = types.InlineKeyboardButton('⬅️',
                                                 callback_data=f'call_button_dict_word:{word}:def_page:{index - 1}')
        buttons.append(button_left)
    if index < number:
        button_right = types.InlineKeyboardButton('➡️',
                                                  callback_data=f'call_button_dict_word:{word}:def_page:{index + 1}')
        buttons.append(button_right)
    keyboard.row(*buttons)
    keyboard.add(button_translate)
    keyboard.add(button_add_to_dictionary)
    return keyboard


def get_keyboard_for_idioms(word: str, index: int, number: int) -> types.InlineKeyboardMarkup:
    keyboard = types.InlineKeyboardMarkup()
    button_translate = types.InlineKeyboardButton('🌐 Перевод',
                                                  callback_data=f'call_translate:{word}:{index}:keyboard_for_idioms')
    buttons = []
    if index > 0:
        button_left = types.InlineKeyboardButton('⬅️', callback_data=f'call_button_idiom:{word}:def_page:{index - 1}')
        buttons.append(button_left)
    if index < number:
        button_right = types.InlineKeyboardButton('➡️', callback_data=f'call_button_idiom:{word}:def_page:{index + 1}')
        buttons.append(button_right)
    keyboard.add(*buttons)
    keyboard.add(button_translate)
    return keyboard


def get_keyboard_for_scrolling(index: int, number: int) -> types.InlineKeyboardMarkup:
    keyboard = types.InlineKeyboardMarkup()
    buttons = []
    if index > 0:
        button_left = types.InlineKeyboardButton('⬅️', callback_data=f'call_button_scroll:{index - 1}')
        buttons.append(button_left)
    if index < number:
        button_right = types.InlineKeyboardButton('➡️', callback_data=f'call_button_scroll:{index + 1}')
        buttons.append(button_right)
    keyboard.add(*buttons)
    return keyboard


def get_keyboard_for_phrasal_verb(phrase: str) -> types.InlineKeyboardMarkup:
    keyboard = types.InlineKeyboardMarkup()
    button_translate = types.InlineKeyboardButton('🌐 Перевод',
                                                  callback_data=f'call_translate:{phrase}:0:keyboard_for_phrasal_verb')
    keyboard.add(button_translate)
    return keyboard
