# Таблица cart_items. Только SQL.


# КВЕСТ 5
async def add_to_cart(conn, user_id, bouquet_id):
	"""Добавить или увеличить на 1. Вернуть новое количество."""
	# TODO: on conflict ... do update (ТЗ, раздел 10). Что такое составной ключ?
	pass


async def get_cart(conn, user_id):
	"""Строки корзины с названием и ценой."""
	# TODO: join cart_items и bouquets
	pass


async def clear_cart(conn, user_id):
	pass


# КВЕСТ 10
async def remove_one(conn, user_id, bouquet_id):
	"""Уменьшить на 1 или удалить строку."""
	# Подумай: check (quantity > 0) не даст записать 0.
	pass
