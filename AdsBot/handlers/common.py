# Общие команды: /start, Cancel, /about, /stats.
# Этот роутер подключается ПЕРВЫМ, чтобы Cancel работал в любой форме (слайд 13).
import logging

from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from database.users_repo import save_user
from keyboards import main_kb

router = Router()


# КВЕСТ 2
@router.message(CommandStart())
async def start(message: Message, pool):
    # TODO:
    # 1. async with pool.acquire() as conn:  (слайд 21)
    # 2.     save_user(...)  id: message.from_user.id, имя: message.from_user.first_name
    # 3. ответь приветствием с reply_markup=main_kb
    # Импорты save_user и main_kb добавь сам наверху.
    async with pool.acquire() as conn:
        id = message.from_user.id
        name = message.from_user.first_name
        await save_user(conn, id, name)
    logging.info("Пользователь сохранён: %s (%s)", name, id)
    await message.answer("Hello! The bot is running <3",reply_markup=main_kb)


# КВЕСТ 3
@router.message(F.text == "Cancel")
async def cancel(message: Message, state: FSMContext):
    # TODO: очисти состояние и верни главное меню.
    pass


# КВЕСТ 6
@router.message(Command("about"))
async def about(message: Message):
    # TODO: одно предложение о боте.
    pass


# КВЕСТ 7
@router.message(Command("stats"))
async def stats(message: Message, pool):
    # TODO: два числа из двух репозиториев, формат:
    # Users: 2
    # Ads: 2
    pass
