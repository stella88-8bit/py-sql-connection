# КВЕСТ 4. Каталог (Лекция 3, слайды 47-50)
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import StateFilter

from database.catalog_repo import get_buildings, get_rooms
from keyboards import buildings_kb, rooms_kb

router = Router()

@router.message(StateFilter(None), F.text == 'Catalog')
async def catalog(message: Message, pool):
	# TODO фильтр: текст Catalog.
	# get_buildings -> 'Choose a building:' + buildings_kb(...)
	# Подумай: что если нажать Catalog посреди формы? По ТЗ это «лишний текст».
	#   Как сделать, чтобы обработчик работал только без состояния? (StateFilter(None))
	#   То же самое для My reservations, Profile, Reports.
	buildings = await get_buildings(pool)

	await message.answer(f'Choose a building: ', reply_markup=buildings_kb(buildings))


# Образец callback: достал id -> база -> пусто? -> ответ -> answer()
@router.callback_query(F.data.startswith('building_'))
async def building(callback: CallbackQuery, pool):
	building_id = int(callback.data.split('_')[1])
	rooms = await get_rooms(pool, building_id)
	if not rooms:
		await callback.answer('Nothing here yet.')
		return
	await callback.message.answer('Choose a room:', reply_markup=rooms_kb(rooms))
	await callback.answer()
