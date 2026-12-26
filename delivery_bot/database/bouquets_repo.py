# Таблица bouquets. Только SQL, первым аргументом conn.
# Подсказка: у pool тоже есть fetch / fetchrow / execute, поэтому вместо conn можно передать pool.


# КВЕСТ 4. Образец.
async def get_bouquets(conn, category):
	return await conn.fetch(
		'select id, title, price from bouquets '
		'where category = $1 and is_active order by title',
		category,
	)


async def get_bouquet(conn, bouquet_id):
	"""Один активный букет или None."""
	# TODO: какой метод вернёт одну строку?
	pass


# КВЕСТ 8
async def add_bouquet(conn, title, category, price, photo_id):
	"""Вернуть id нового букета."""
	pass


async def hide_bouquet(conn, bouquet_id):
	"""True или False. Букет не удаляем. Почему?"""
	pass
