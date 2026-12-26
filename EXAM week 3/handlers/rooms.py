# КВЕСТ 5 и 8. Карточка и оценка.
from aiogram import Router, F
from aiogram.types import CallbackQuery

from database.catalog_repo import get_room
from database.ratings_repo import can_rate, save_rating
from database.users_repo import get_user
from keyboards import card_kb

router = Router()


@router.callback_query(F.data.startswith('room_'))
async def card(callback: CallbackQuery, pool):
	room_id = int(callback.data.split('_')[1])	# 'room_5' -> 5
	room = await get_room(pool, room_id)
	if room['votes']:
		rating = f"{room['rating']} ({room['votes']})"
	else:
		rating = 'no ratings yet'
	await callback.message.answer(
		f"{room['title']}\n"
		f"Building: {room['building']}\n"
		f"Price: {room['price']} somoni\n"
		f"Rating: {rating}",
		reply_markup=card_kb(room_id),
	)
	await callback.answer()


@router.callback_query(F.data.startswith('rate_'))
async def rate(callback: CallbackQuery, pool):
	parts = callback.data.split('_')	# 'rate_5_4' -> ['rate', '5', '4']
	room_id = int(parts[1])
	stars = int(parts[2])
	if not await can_rate(pool, callback.from_user.id, room_id):
		await callback.answer("You can't rate it: you have no reservation.")
		return
	await save_rating(pool, callback.from_user.id, room_id, stars)
	await callback.answer(f'Your rating: {stars}')
