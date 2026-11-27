# English Assistant Telegram Bot

Telegram-бот для изучения английского: определения слов (Oxford Learner's Dictionaries), примеры, идиомы, фразовые глаголы, проверка грамматики, перевод на русский и личный словарь.

## Запуск

```bash
pip install -r requirements.txt
cp .env.example .env   # укажите BOT_TOKEN
python bot.py
```

`language-tool-python` требует установленную Java.

## Структура

```
bot.py               точка входа, запуск polling
config.py            настройки (токен из .env, пути к БД, URL, заголовки)
loader.py            экземпляр TeleBot
database.py          SQLite: состояния пользователей и личный словарь
keyboards.py         inline-клавиатуры
handlers/
  commands.py        /start, /help, /mydict, /cleardict
  menu.py            кнопки главного меню (выбор режима)
  states.py          обработка текста в зависимости от режима
  callbacks.py       inline-кнопки: листание, перевод, добавление в словарь
services/
  oxford.py          парсинг Oxford Learner's Dictionaries
  grammar.py         исправление грамматики и опечаток
  translator.py      перевод определений
utils/
  text.py            проверка слова, разбиение длинных сообщений
```
