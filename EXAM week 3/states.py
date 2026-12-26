# КВЕСТЫ 3 и 6. Шаги форм (Лекция 4, слайды 6-7)
# Образец:
#   class Order(StatesGroup):
#   	size = State()
#   	address = State()
from aiogram.fsm.state import State, StatesGroup


class Register(StatesGroup):
	# TODO квест 3: два шага: имя и город
	name = State()
	city = State()


class Reserve(StatesGroup):
	# TODO квест 6: два шага: количество ночей и подтверждение
	nights = State()
	confirm = State()
