# КВЕСТ 5. Всё, что никто не поймал. Роутер подключается ПОСЛЕДНИМ (слайд 27).
from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message()
async def unknown(message: Message):
    # TODO: коротко подскажи, что нажать.
    pass
