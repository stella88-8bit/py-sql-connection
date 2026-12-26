# ================= ТВОЙ МАРШРУТ (пробный экзамен, 4 часа) =================
# pass = пиши здесь. TODO = что сделать. «Подумай» = тут часто ошибаются.
# Идём по порядку. После каждого квеста перезапускай бота и проверяй.
#
# Квест  Задание          Файлы по порядку                                   ~время
#  1     1 Таблицы        database/db.py                                     25 мин
#  2     2 Запуск         config.py -> database/db.py -> main.py             15 мин
#  3     3 Регистрация    users_repo -> states -> keyboards -> common -> other  45 мин
#  4     4 Каталог        catalog_repo -> keyboards -> handlers/catalog       30 мин
#  5     5 Карточка       catalog_repo -> keyboards -> handlers/rooms         20 мин
#  6     6 Бронь          states -> reservations_repo -> handlers/reservations 30 мин
#  7     7 My reservations  те же файлы                                       20 мин
#  8     8 Оценка         ratings_repo -> handlers/rooms                      15 мин
#  9     9 Профиль        reservations_repo -> handlers/profile               10 мин
# 10-13  Отчёты           reports_repo -> keyboards -> handlers/reports       30 мин
#
# Отчёты 10-13 не зависят друг от друга: застрял, переходи к следующему.
# ===========================================================================

# КВЕСТ 2. Запуск (Лекция 3, слайды 13-15; Лекция 4, слайды 20, 26, 27)
#
# TODO, шаги внутри main():
#   1. bot = Bot(token=BOT_TOKEN), dp = Dispatcher()
#   2. pool = await get_pool()            (из database/db.py, ОДИН раз)
#   3. await create_tables(pool)
#   4. dp.include_routers(...) в таком порядке:
#      common, catalog, rooms, reservations, profile, reports, other
#   5. await dp.start_polling(bot, pool=pool)   -> pool придёт в обработчики
#   6. в finally: await pool.close()
# И внизу файла: запуск main() через asyncio.run.
# Подумай: почему common первый, а other последний?
import asyncio

from aiogram import Bot, Dispatcher

from config import BOT_TOKEN

from database.db import get_pool, create_tables

from handlers import common, catalog, rooms, reservations, profile, other


bot = Bot(BOT_TOKEN)
dp = Dispatcher()

async def main():
	pool = await get_pool()
	await create_tables(pool)
	dp.include_routers(common.router, catalog.router, rooms.router, reservations.router, profile.router, other.router)	# новые роутеры ставь перед other
	try:
		await dp.start_polling(bot, pool=pool)
	finally:
		await pool.close()


if __name__ == '__main__':
	asyncio.run(main())


# ================= БОСС-ПРОВЕРКА (делай в самом конце) =====================
# [ ] 5 проверочных INSERT из задания 2 дают ошибку
# [ ] после перезапуска бот помнит тебя
# [ ] Cancel работает в регистрации и в брони, тексты разные
# [ ] стикер во время формы и непонятный текст вне формы
# [ ] имя из 51 буквы; ночей: 0, 15, -1, 2.5, abc, стикер
# [ ] два раза My reservations и отмена в обоих сообщениях
# [ ] после каждой inline-кнопки нет «часиков»
# [ ] Profile без броней показывает 0 и 0
# [ ] в handlers/ нет SQL, в SQL нет f-строк
# [ ] отчёты на начальных данных совпадают с ТЗ
#
# ================= КАК НА ЭКЗАМЕНЕ (ответь вслух) =========================
# 1. Почему telegram_id это bigint?
# 2. Чем left join отличается от join? Где он здесь нужен?
# 3. Зачем group by? Чем where отличается от having?
# 4. Что вернёт sum по пустому набору строк?
# 5. Зачем $1 вместо f-строки?
# 6. Что делает state.clear()?
# ===========================================================================
