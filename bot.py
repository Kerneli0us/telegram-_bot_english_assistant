from loader import bot

# Handlers are registered on import; the catch-all state handler must come after the menu handlers.
from handlers import commands, menu, states, callbacks  # noqa: F401


if __name__ == '__main__':
    bot.infinity_polling(timeout=40)
