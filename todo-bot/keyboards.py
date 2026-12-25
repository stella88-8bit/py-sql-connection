# Обычная клавиатура под полем ввода: кнопки отправляют текст как сообщение.

# TODO: импортируй KeyboardButton и ReplyKeyboardMarkup из aiogram.types.
from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

# Собери keyboard как список рядов KeyboardButton с текстами:

# «Список», «Задача», «Добавить», «Изменить», «Готово», «Удалить».

# Верни ReplyKeyboardMarkup(keyboard=..., resize_keyboard=True).

# Эти тексты должны совпадать с фильтрами в handlers.py. InlineKeyboard не нужен.

def main_keyboard(): pass