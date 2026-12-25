# Точка входа. Здесь нет SQL-запросов — они в db.py и tasks_repo.py.

# TODO: импортируй asyncio, Bot, Dispatcher, load_config, db и router из handlers.
import asyncio
from aiogram import Bot, Dispatcher

# 1. Получи token и database_url из load_config().

# 2. Открой conn, вызови create_tables(conn), закрой conn в finally.

# 3. Создай Bot(token=token) и Dispatcher; подключи router.

# 4. Запусти await dp.start_polling(bot, database_url=database_url).

# Значение database_url aiogram передаст обработчикам с одноимённым аргументом.

# 5. Закрой bot.session в finally. После реализации вызови asyncio.run(main())

# внутри if __name__ == "__main__": чтобы файл запускался напрямую.

async def main(): pass