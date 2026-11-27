from deep_translator import GoogleTranslator


def translate_definitions(deflist: list, index: int) -> str:
    text: str = deflist[index]
    result = ''
    pos = 0
    while True:
        start_index = text.find(' DEFINITION:', pos)
        if start_index == -1:
            result += text[pos:]
            break
        end_index = text.find('\n\nEXAMPLES:', start_index)
        if end_index == -1:
            end_index = text.find(' DEFINITION', start_index + len('DEFINITION:'))
        result += text[pos:start_index + len('DEFINITION:')]
        text_to_translate = text[start_index + len('DEFINITION:'):end_index]
        translated = GoogleTranslator(source='auto', target='ru').translate(text=text_to_translate)
        result += translated
        pos = end_index
    return result
