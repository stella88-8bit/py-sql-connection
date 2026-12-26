# Таблицы orders и order_items. Только SQL.


# КВЕСТ 6
async def create_order(conn, user_id, address, delivery_date):
	"""id заказа или None, если корзина пустая."""
	# TODO внутри async with conn.transaction():  (ТЗ, раздел 10)
	#   1. delete from cart_items ... returning  -> что было в корзине
	#   2. пусто -> вернуть None
	#   3. insert в orders ... returning id
	#   4. insert в order_items, цену взять из bouquets
	# Подумай: что случится без транзакции, если шаг 4 упадёт?
	# Здесь нужен именно conn, а не pool. Почему?
	pass


async def get_user_orders(conn, user_id):
	"""Последние 10 заказов с суммой."""
	# TODO: join + sum + group by
	pass


async def get_order_items(conn, order_id):
	pass


# КВЕСТ 9
async def get_order(conn, order_id):
	"""Заказ с именем и телефоном клиента или None."""
	pass


async def get_open_orders(conn):
	pass


async def change_status(conn, order_id, old_status, new_status):
	"""id клиента или None."""
	# Подумай: как одним update проверить старый статус и получить user_id?
	pass


# КВЕСТ 10
async def cancel_order(conn, order_id, user_id):
	"""True или False. Только свой и только new."""
	pass


# КВЕСТ 11: функции статистики придумай сам
