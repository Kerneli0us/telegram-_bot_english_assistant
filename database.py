import sqlite3

from config import STATE_DB_PATH, DICT_DB_PATH

data_state_base = sqlite3.connect(STATE_DB_PATH, check_same_thread=False)
cursor = data_state_base.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users_state (
    user_id INTEGER PRIMARY KEY,
    state TEXT
    )
    """)
data_state_base.commit()

data_dict_base = sqlite3.connect(DICT_DB_PATH, check_same_thread=False)
second_cursor = data_dict_base.cursor()
second_cursor.execute("""
    CREATE TABLE IF NOT EXISTS users_dict (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    word TEXT,
    definitions TEXT
    )
    """)
data_dict_base.commit()


def insert_state_values(user_id: int, state: str):
    cursor.execute("""
    REPLACE INTO users_state (user_id,state) VALUES (?,?)
    """, (user_id, state))
    data_state_base.commit()


def select_state_values(user_id: int):
    cursor.execute("""
    SELECT state FROM users_state WHERE user_id = ?
    """, (user_id,))
    result = cursor.fetchone()
    return result[0] if result else None


def insert_definitions(user_id: int, word: str, definitions: str):
    second_cursor.execute("""
    INSERT INTO users_dict (user_id,word,definitions) VALUES (?,?,?)
    """, (user_id, word, definitions))
    data_dict_base.commit()


def select_definitions(user_id: int):
    second_cursor.execute("""
    SELECT word, definitions FROM users_dict WHERE user_id = ?
    """, (user_id,))
    result = second_cursor.fetchall()
    return result


def clear_definitions(user_id: int):
    second_cursor.execute("""
    DELETE FROM users_dict WHERE user_id = ?
    """, (user_id,))
    data_dict_base.commit()
