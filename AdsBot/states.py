from aiogram.fsm.state import State, StatesGroup


class NewAd(StatesGroup):
    title = State()
    price = State()
    photo = State()