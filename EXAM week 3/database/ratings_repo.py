# КВЕСТ 8. Оценки.


async def can_rate(pool, user_id, room_id):
	# КВЕСТ 8. Подзапрос внутри exists: True или False.
	return await pool.fetchval(
		'''
		select exists(
			select 1 from reservations
			where user_id = $1 and room_id = $2 and status in ('new', 'done')
		)
		''',
		user_id, room_id,
	)


async def save_rating(pool, user_id, room_id, stars):
	# Оценка уже есть -> заменяем. excluded.stars это новое значение из values.
	await pool.execute(
		'''
		insert into ratings (user_id, room_id, stars) values ($1, $2, $3)
		on conflict (user_id, room_id) do update set stars = excluded.stars
		''',
		user_id, room_id, stars,
	)
