# КВЕСТ 1 и 2. Пул и таблицы (Лекция 1, слайды 17, 28; Лекция 4, слайды 17-18)
# SQL пиши в своём стиле: строчные слова, serial, табы.
import asyncpg

from config import DATABASE_URL


# Образец готов: один пул на весь бот.
async def get_pool():
	return await asyncpg.create_pool(DATABASE_URL)


async def create_tables(pool):
	# Образец первой таблицы. «Все столбцы обязательные» = not null у каждого
	# (primary key уже сам not null).
	await pool.execute("""
		create table if not exists users(
			telegram_id bigint primary key,
			name varchar(50) not null,
			city varchar(50) not null
		)
	""")

	# Остальные 4 напиши сам, каждую отдельным await pool.execute(...).
	# Имена таблиц и столбцов строго как в ТЗ, иначе не вставятся данные.
	#
	# TODO 2. buildings: id, title
	#   id ставит база. title до 50 символов, двух одинаковых быть не может.
	await pool.execute('''
		create table if not exists buildings(
			id serial primary key,
			title varchar(50) unique not null
		)
''')
	# TODO 3. rooms: id, building_id, title, price
	#   building_id ссылается на buildings (references).
	#   price больше 0 -> check (...)
	await pool.execute('''
		create table if not exists rooms(
			id serial primary key,
			building_id int not null,
			foreign key (building_id) references buildings(id),
			title varchar(50) not null,
			price int not null check (price > 0)
		)
''')
	# TODO 4. reservations: id, user_id, room_id, nights, status
	#   две ссылки. Какого типа должен быть user_id, если он смотрит на telegram_id?
	#   nights от 1 до 14 -> check (... between ... and ...)
	#   status только new / done / canceled -> check (status in (...))
	#   если не указан, то new -> default
	await pool.execute('''
		create table if not exists reservations(
			id serial primary key,
			user_id bigint not null,
			foreign key (user_id) references users(telegram_id),
			room_id int not null,
			foreign key (room_id) references rooms(id),
			nights int not null check (nights between 1 and 14),
			status varchar(50) not null check (status in ('new', 'done', 'canceled')) default 'new'
		)
''')
	# TODO 5. ratings: user_id, room_id, stars
	#   stars от 1 до 5.
	#   Один человек = одна оценка на комнату. Это primary key из ДВУХ столбцов,
	#   пишется отдельной строкой в конце: primary key (столбец1, столбец2)
	await pool.execute('''
		create table if not exists ratings(
			user_id bigint not null,
			foreign key (user_id) references users(telegram_id),
			room_id int not null,
			foreign key (room_id) references rooms(id),
			stars int not null check (stars between 1 and 5),
			primary key (user_id, room_id)
		)
''')
	# Подумай: в каком порядке создавать таблицы из-за references?
	# Подумай: create table if not exists не меняет уже созданную таблицу.
	#   Ошибся в ней -> drop table в pgAdmin и перезапуск бота.
	pass


# Проверка квеста: запусти бота, выполни в pgAdmin код с данными из задания 2,
# потом 5 «плохих» INSERT по одному. Все пять должны упасть. Потом данные ещё раз.
