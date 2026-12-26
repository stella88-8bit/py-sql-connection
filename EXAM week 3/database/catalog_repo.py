# КВЕСТ 4 и 5. Корпуса и комнаты.


# Образец: много строк.
async def get_rooms(pool, building_id):
	return await pool.fetch(
		'select id, title, price from rooms where building_id = $1 order by title',
		building_id,
	)


async def get_buildings(pool):
	# КВЕСТ 4. Корпуса по алфавиту + число комнат. ОДИН запрос.
	# Нужны: left join, group by, count, order by.
	# Похожий пример на других таблицах (авторы и их книги):
	#   select a.id, a.name, count(b.id) as total
	#   from authors a
	#   left join books b on b.author_id = a.id
	#   group by a.id
	# Подумай: почему count(b.id), а не count(*)? Что покажет New House?
	return await pool.fetch(
		'''
		select b.id, b.title, count(r.id) as total from buildings b left join rooms r on r.building_id = b.id group by b.id order by title
'''
	)


async def get_room(pool, room_id):
	# КВЕСТ 5. Одна строка: комната, корпус, цена, средняя оценка и число оценок.
	# left join: комната без оценок не должна пропасть.
	# as: у комнаты и корпуса столбец называется title, различаем их.
	return await pool.fetchrow(
		'''
		select r.title, b.title as building, r.price,
			round(avg(rt.stars), 1) as rating,
			count(rt.stars) as votes
		from rooms r
		join buildings b on b.id = r.building_id
		left join ratings rt on rt.room_id = r.id
		where r.id = $1
		group by r.id, b.title
		''',
		room_id,
	)
