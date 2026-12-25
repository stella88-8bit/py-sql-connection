# КВЕСТ 4. Все объявления (слайд 47).
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from keyboards import ads_kb
# TODO: импортируй get_last_ads и get_ad

router = Router()


@router.message(F.text == "All ads")
async def show_ads(message: Message, pool):
    # TODO: взять объявления из базы.
    # Пусто -> "No ads yet. Be the first!"
    # Иначе -> "New ads:" с reply_markup=ads_kb(ads)
    pass


@router.callback_query(F.data.startswith("ad_"))
async def show_ad(callback: CallbackQuery, pool):
    # TODO:
    # 1. достать число из callback.data (split, слайд 50 лекции 3)
    # 2. get_ad; если None -> callback.answer("This ad is deleted.", show_alert=True)
    # 3. callback.message.answer_photo(photo_id, caption=название, цена, продавец)
    # 4. callback.answer()  Зачем? Убери и посмотри на кнопку.
    pass
