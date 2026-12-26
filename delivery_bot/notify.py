# КВЕСТ 9. Сообщение другому человеку. Готовый образец (ТЗ, раздел 10).
from aiogram.exceptions import TelegramAPIError


async def notify(bot, user_id, text, reply_markup=None):
	try:
		await bot.send_message(user_id, text, reply_markup=reply_markup)
	except TelegramAPIError:
		return False
	return True

# Подумай: кого и когда ты будешь так уведомлять? Выпиши все 5 случаев из раздела 7.
