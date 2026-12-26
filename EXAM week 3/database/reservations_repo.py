# КВЕСТ 6, 7, 9. Брони. status = 'canceled' в суммах и счётчиках не участвует.


async def add_reservation(pool, user_id, room_id, nights):
	# КВЕСТ 6. insert ... returning id  -> номер нужен для ответа бота.
	# status не передаём: почему? Метод: тот, что возвращает одно значение.
	return await pool.fetchval(
		'''
		insert into reservations(user_id, room_id, nights)
		values ($1, $2, $3) returning id
''', user_id, room_id, nights
	)


async def get_reservations(pool, user_id):
	# КВЕСТ 7. Все статусы, новые сверху. Сумму считает SQL.
	return await pool.fetch(
		'''
		select res.id, r.title, res.nights, res.nights * r.price as total, res.status
		from reservations res
		join rooms r on r.id = res.room_id
		where res.user_id = $1
		order by res.id desc
		''',
		user_id,
	)


async def cancel_reservation(pool, reservation_id, user_id):
	# КВЕСТ 7. Своя и только new. Не получилось -> None.
	return await pool.fetchval(
		'''
		update reservations set status = 'canceled'
		where id = $1 and user_id = $2 and status = 'new'
		returning id
		''',
		reservation_id, user_id,
	)


async def get_profile_stats(pool, user_id):
	# КВЕСТ 9. Без group by: вся выборка сжимается в одну строку.
	# coalesce: sum по пустому набору даёт null, а нужен 0.
	return await pool.fetchrow(
		'''
		select count(res.id) as total, coalesce(sum(res.nights * r.price), 0) as spent
		from reservations res
		join rooms r on r.id = res.room_id
		where res.user_id = $1 and res.status <> 'canceled'
		''',
		user_id,
	)
