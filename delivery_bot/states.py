# Шаги всех форм. Сколько вопросов, столько состояний.
# TODO квест 2: в ТЗ форма называется Register (сейчас UserState).
# TODO квест 6: class Checkout с шагами address, day, confirm.
# TODO квест 8: class NewBouquet с шагами title, category, price, photo.
# TODO квест 12: шаг для текста рассылки.

from aiogram.fsm.state import StatesGroup, State


class UserState(StatesGroup):
    name = State()
    phone = State()