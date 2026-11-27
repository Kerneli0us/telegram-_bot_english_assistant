from config import MAX_MESSAGE_LENGTH


def is_english(word):
    if len(word) <= 1:
        return False
    allowed = set("-'")
    return all(
        (c.isascii() and c.isalpha()) or c in allowed
        for c in word
    )


def split_final_list(final_list: list):
    max_len = MAX_MESSAGE_LENGTH
    result = []
    for element in final_list:
        if len(element) <= max_len:
            result.append(element)
            continue
        split_index = -1
        i = 1
        while True:
            candidate = element.find(f'{i} DEFINITION')
            if candidate == -1:
                break
            if candidate > max_len:
                break
            split_index = candidate
            i += 1
        if split_index == -1:
            split_index = max_len
        result.append(element[:split_index - 1])
        remain_part = element[split_index:]
        result.extend(split_final_list([remain_part]))
    return result
