# КВЕСТ 2. «Менеджер ресторана»: всё соединяет и запускает (слайд 48).
# Здесь нет обработчиков и нет SQL. Весь файл меньше 40 строк.

# TODO: импорты
#   asyncio; Bot и Dispatcher из aiogram
#   BOT_TOKEN из config
#   create_pool и create_tables из database.db
#   роутеры из handlers
import asyncio
import logging
from aiogram import Bot, Dispatcher
from config import BOT_TOKEN
import database.db
from handlers import common, new_ad, catalog, my_ads, search, other
from logger import setup_logging, log_event


# TODO: async def main():
#   1. bot и dp
bot = Bot(BOT_TOKEN)

dp = Dispatcher()
dp.message.outer_middleware(log_event)
dp.callback_query.outer_middleware(log_event)

#   2. dp.include_routers(...)  порядок: common, new_ad, catalog, my_ads, search, other
dp.include_routers(
    common.router,
    new_ad.router,
    catalog.router,
    my_ads.router,
    search.router,
    other.router
)
#   3. pool = await create_pool()

async def main():
    pool = await database.db.create_pool()
    
    async with pool.acquire() as conn:
        await database.db.create_tables(conn)
        
    logging.info("Бот запущен")
    try:
        await dp.start_polling(bot, pool=pool)
    finally:
        await pool.close()
        logging.info("Бот остановлен")

#   4. взять conn из pool и вызвать create_tables
#   5. try: await dp.start_polling(bot, pool=pool)
#      finally: await pool.close()

# TODO: запуск main() через asyncio.run, только если файл запущен напрямую
if __name__ == "__main__":
    setup_logging()
    asyncio.run(main())
