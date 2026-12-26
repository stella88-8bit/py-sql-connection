# КВЕСТ 9. Профиль.
from aiogram import Router, F
from aiogram.filters import StateFilter
from aiogram.types import Message

from database.users_repo import get_user
from database.reservations_repo import get_profile_stats

router = Router()


@router.message(StateFilter(None), F.text == 'Profile')
async def profile(message: Message, pool):
	user = await get_user(pool, message.from_user.id)
	if not user:
		await message.answer('Please register first: /start')
		return
	stats = await get_profile_stats(pool, message.from_user.id)
	await message.answer(
		f"Name: {user['name']}\n"
		f"City: {user['city']}\n"
		f"Reservations: {stats['total']}\n"
		f"Spent: {stats['spent']} somoni"
	)
