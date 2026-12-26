# КВЕСТ 3. Запросы про пользователей (Лекция 1, слайды 21-24, 29; Лекция 4, слайд 19)


# Образец: одна строка или None.
async def get_user(pool, telegram_id):
	return await pool.fetchrow(
		'select name, city from users where telegram_id = $1',
		telegram_id,
	)


async def add_user(pool, telegram_id, name, city):
	# TODO: insert с тремя параметрами $1, $2, $3.
	# Строки назад не нужны. Какой метод: fetch, fetchrow или execute?
	await pool.execute(
		'''insert into users (telegram_id, name, city)
		values ($1, $2, $3)''', telegram_id, name, city
	)
