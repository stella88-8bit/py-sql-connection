# КВЕСТ 4. Категории -> список -> карточка (ТЗ, раздел 6.2).
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from database.bouquets_repo import get_bouquets, get_bouquet

router = Router()


@router.message(F.text == 'Catalog')
async def show_categories(message: Message):
	# TODO: "Choose a category:" + categories_kb() (образец в keyboards.py)
	pass


# Образец callback-обработчика: достал данные -> спросил базу -> ответил -> answer()
@router.callback_query(F.data.startswith('cat_'))
async def show_category(callback: CallbackQuery, pool):
	category = callback.data.split('_')[1]
	bouquets = await get_bouquets(pool, category)
	lines = [f"{b['title']} - {b['price']} somoni" for b in bouquets]
	await callback.message.answer(f"{category}:\n" + '\n'.join(lines))
	await callback.answer()
	# TODO: по ТЗ букеты это кнопки, а не текст. Замени lines на bouquets_kb(bouquets).


@router.callback_query(F.data.startswith('bouquet_'))
async def show_bouquet(callback: CallbackQuery, pool):
	# TODO: нет букета -> "This bouquet is not available." (show_alert)
	# Есть photo_id -> answer_photo, нет -> обычный текст. Кнопка Add to cart.
	pass

# КВЕСТ 8: напиши обработчик кнопки Hide. Подумай: кто может её нажать?
