import os

from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
if not BOT_TOKEN:
    raise RuntimeError('BOT_TOKEN is not set. Add it to .env or environment variables.')

STATE_DB_PATH = os.getenv('STATE_DB_PATH', 'users_state.db')
DICT_DB_PATH = os.getenv('DICT_DB_PATH', 'users_dict.db')

GRAMMAR_MODEL_NAME = 'leslyarun/grammatical-error-correction'

OXFORD_BASE_URL = 'https://www.oxfordlearnersdictionaries.com/definition/english'

HEADERS = {
    'User-Agent':
        'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 YaBrowser/25.10.0.0 Safari/537.36'
}

MAX_MESSAGE_LENGTH = 4096
