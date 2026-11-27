import requests
from bs4 import BeautifulSoup

from config import HEADERS, OXFORD_BASE_URL


def get_soup(url):
    request = requests.get(url, headers=HEADERS, timeout=70)
    if request.status_code == 200:
        return BeautifulSoup(request.text, 'lxml')
    else:
        return None


def get_part_of_speech(soup):
    if soup:
        part_of_speech = soup.find('span', class_='pos')
        if part_of_speech:
            return part_of_speech.text
        else:
            return None
    else:
        return None


def get_idioms_defenitions_with_examples(word):
    final_list = []
    found_any = False
    for i in range(1, 6):
        url = f"{OXFORD_BASE_URL}/{word}_{i}"
        list_el = ''
        soup = get_soup(url)
        part_of_speech = get_part_of_speech(soup)
        if part_of_speech:
            list_el += f'{part_of_speech.upper()}: \n\n'
            main_tags = soup.select('span.idm-g')
            if not main_tags:
                continue
            found_any = True
            for index, tag in enumerate(main_tags, start=1):
                idiom = tag.find('span', class_='idm')
                list_el += f'IDIOM: {idiom.text} \n\n'
                all_definitions = tag.select('span.def')
                if all_definitions:
                    for definition in all_definitions:
                        list_el += f'{index} DEFINITION: {definition.text} \n\n'
                else:
                    list_el += 'No definitions were found\n\n'
                examples = tag.select('span.x')
                if examples:
                    list_el += 'EXAMPLES: \n'
                    for el in range(len(examples)):
                        if el == (len(examples) - 1):
                            list_el += f'• {examples[el].text} \n\n'
                        else:
                            list_el += f'• {examples[el].text} \n'
                else:
                    list_el += 'No examples were found\n\n'
            final_list.append(list_el)
        else:
            break
    return final_list if found_any else  []


def get_definitions(word):
    final_list = []
    for i in range(1, 6):
        list_el = ''
        url = f"{OXFORD_BASE_URL}/{word}_{i}"
        soup = get_soup(url)
        part_of_speech = get_part_of_speech(soup)
        if part_of_speech:
            list_el += f'{part_of_speech.upper()}: \n\n'
            main_tags = soup.select('div > ol .sense')
            for index, sense in enumerate(main_tags, start=1):
                alldefinitions = sense.select('.def')
                if alldefinitions:
                    for el in alldefinitions:
                        list_el += f'{index} DEFINITION: {el.text} \n\n'
                else:
                    list_el += 'No definitions were found\n\n'
        else:
            break
        final_list.append(list_el)
    return final_list


def get_word_definitions_with_examples(word):
    final_list = []
    for i in range(1, 6):
        list_el = ''
        url = f"{OXFORD_BASE_URL}/{word}_{i}"
        soup = get_soup(url)
        part_of_speech = get_part_of_speech(soup)
        if part_of_speech:
            list_el += f'{part_of_speech.upper()}: \n\n'
            main_tags = soup.select('div > ol .sense')
            for index, sense in enumerate(main_tags, start=1):
                alldefinitions = sense.select('.def')
                if alldefinitions:
                    for el in alldefinitions:
                        list_el += f'{index} DEFINITION: {el.text} \n\n'
                else:
                    list_el += 'No definitions were found'
                examples = sense.select('.x')
                if examples:
                    list_el += 'EXAMPLES: \n'
                    for el in range(len(examples)):
                        if el == (len(examples) - 1):
                            list_el += f'• {examples[el].text} \n\n'
                        else:
                            list_el += f'• {examples[el].text} \n'
                else:
                    list_el += 'No examples were found\n\n'
        else:
            break
        final_list.append(list_el)
    return final_list


def find_phrasal_verbs(word):
    result = ''
    url = f'{OXFORD_BASE_URL}/{word}_1?q={word}'
    soup = get_soup(url)
    main_tags = soup.select('li.li')
    for tag in main_tags:
        phrasal_verb_tag = tag.find('span', class_='xh')
        if phrasal_verb_tag:
            result += f'• {phrasal_verb_tag.text}\n'
    if result:
        return result
    else:
        return None


def get_phrasal_verbs_definitions(phrase: str):
    result = ''
    words = phrase.split()
    if len(words) == 0:
        return None
    if len(words) > 2:
        return None
    if len(words) == 2:
        url = f'{OXFORD_BASE_URL}/{words[0].lower()}-{words[1].lower()}?q={words[0].lower()}+{words[1].lower()}'
        soup = get_soup(url)
        main_tags = soup.select('li.sense')
        if main_tags:
            for index, sense in enumerate(main_tags, start=1):
                alldefinitions = sense.select('.def')
                if alldefinitions:
                    for el in alldefinitions:
                        result += f'{index} DEFINITION: {el.text} \n\n'
                else:
                    result += 'No definitions were found\n\n'
                examples = sense.select('.x')
                if examples:
                    result += 'EXAMPLES: \n'
                    for el in range(len(examples)):
                        if el == (len(examples) - 1):
                            result += f'• {examples[el].text} \n\n'
                        else:
                            result += f'• {examples[el].text} \n'
                else:
                    result += 'No examples were found\n\n'

            return result
        else:
            return None
