from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from aiogram.fsm.context import FSMContext

from database.user_repo import get_user_by_telegram_id, register_user
from states import UserState
from keyboards import send_phone_keyboard


router = Router()

# КВЕСТ 2. /start и регистрация (ТЗ, раздел 6.1).
# TODO: зарегистрированному показать main_kb, новому показать cancel_kb.
# TODO КВЕСТ 3: кнопку Cancel и /help напиши ВЫШЕ шагов формы. Почему выше?
@router.message(CommandStart())
async def start_handler(msg: Message, state: FSMContext, pool):
    user = await get_user_by_telegram_id(pool, msg.from_user.id)
    print(msg)
    if user:
        await msg.answer(f'Welcome back, {user['name']}!')
        return
    
    await state.set_state(UserState.name)
    await msg.answer('Welcome to Lola Flowers! What is your name?!')


# TODO: проверь длину имени (до 100 символов).
# Подумай: что пришлёт человек вместо имени? Стикер сюда попадёт?
@router.message(UserState.name, F.text)
async def name_handler(msg: Message, state: FSMContext):
    await state.update_data(name=msg.text)
    await state.set_state(UserState.phone)
    await msg.answer('Your phone? 9 digits, for example 901234567.', reply_markup=send_phone_keyboard)
    

# TODO: по ТЗ телефон это текст ровно из 9 цифр, проверка is_phone из checks.py.
# Подумай: что сейчас произойдёт, если написать номер текстом? Попробуй и прочитай ошибку.
# TODO: в конце state.clear(), "Nice to meet you, NAME!" и main_kb.
@router.message(UserState.phone)
async def register_user_handler(msg: Message, state: FSMContext, pool):
    phone = msg.contact.phone_number
    data = await state.get_data()
    await register_user(pool=pool,
                        telegram_id=msg.from_user.id,
                        name=data['name'],
                        phone=phone)
    await msg.answer('You successfully registred!')
    

# @router.message()
# async def example(msg: Message):
#     print(msg)
#     await msg.answer(msg)


# КВЕСТ 2
# TODO: кнопка Profile: имя и телефон из базы.
# Подумай: что ответить, если человек ещё не зарегистрирован?
