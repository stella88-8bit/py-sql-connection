# КВЕСТ 3. Форма нового объявления: название -> цена -> фото (слайды 44, 45).
import logging

from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards import main_kb, cancel_kb
from states import NewAd
from database.ads_repo import add_ad
# TODO: импортируй cancel_kb и add_ad, когда напишешь их.

router = Router()

MAX_TITLE = 50


# Образец: шаг 0, человек нажал кнопку.
@router.message(F.text == "New ad")
async def start_ad(message: Message, state: FSMContext):
    await state.set_state(NewAd.title)
    await message.answer("What do you sell?", reply_markup=cancel_kb)
    # TODO: добавь reply_markup=cancel_kb


# Образец: шаг 1. Проверил -> записал -> перешёл дальше -> спросил.
@router.message(NewAd.title, F.text)
async def get_title(message: Message, state: FSMContext):
    if len(message.text) > MAX_TITLE:
        logging.warning("Слишком длинное название: %s букв", len(message.text))
        await message.answer(f"Too long. Maximum {MAX_TITLE} letters.")
        return
    await state.update_data(title=message.text)
    logging.info("Название принято: %s", message.text)
    await state.set_state(NewAd.price)
    await message.answer("Price in somoni?")


@router.message(NewAd.price, F.text)
async def get_price(message: Message, state: FSMContext):
    # TODO: по тем же четырём действиям, что и get_title.
    # Если не число: "Please write a number, for example 250." и return.
    # Подумай: что будет, если ввести 0? Вспомни check в таблице.
    # Сохраняй price как int.
    if not message.text:
        await message.answer("Please send price only as text.")
        return

    try:
        price = int(message.text.strip())
        if price <= 0:
            raise ValueError
    except ValueError:
        await message.answer("Please write a number, for example 250.")
        return
    await state.update_data(price=message.text)
    await state.set_state(NewAd.photo)

    await message.answer(f"Price {price} has been saved!")

    


@router.message(NewAd.photo, F.photo)
async def get_photo(message: Message, state: FSMContext, pool):
    # TODO:
    # 1. data = await state.get_data()
    # 2. file_id самой большой версии фото (слайд 33)
    # 3. add_ad(...) через pool
    # 4. state.clear()
    # 5. "Ad 1 is ready!" и главное меню
    # Лог после действия: logging.info("Объявление %s создано", ad_id)
    pass


@router.message(NewAd.photo)
async def not_photo(message: Message):
    # TODO: скажи, что нужно фото.
    # Подумай: почему эта функция стоит ПОСЛЕ get_photo?
    pass
