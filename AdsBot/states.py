# Шаги форм. Правило: сколько вопросов, столько состояний (слайд 7).
from aiogram.fsm.state import State, StatesGroup


class NewAd(StatesGroup):
    title = State()
    price = State()
    photo = State()


# КВЕСТ 10
# TODO: группа ChangePrice с одним шагом price


# КВЕСТ 11
# TODO: группа Search с одним шагом word
