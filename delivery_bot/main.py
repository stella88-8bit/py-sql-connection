# КВЕСТ 1. Запуск. Пул создаём ОДИН раз, здесь.
# TODO (по ходу квестов): подключай новые роутеры по порядку:
#   common, catalog, cart, orders, admin, broadcast, other (other всегда последний)
# Подумай: try/except с print прячет, на какой строке ошибка. Нужен ли тут except?
# Подумай: что будет в finally, если пул не успел создаться?

import asyncio

from aiogram import Bot, Dispatcher

from handlers import common
from database.db import create_tables, get_connection

from config import BOT_TOKEN


bot = Bot(BOT_TOKEN)
dp = Dispatcher()


async def main():
    global pool
    
    pool = await get_connection()
    try:
        await create_tables(pool)
        dp.include_routers(common.router)
        await dp.start_polling(bot, pool=pool)
    except Exception as e:
        print('Error from main:', e)
    finally:
        await pool.close()


asyncio.run(main())
