# КВЕСТ 1. Пул и таблицы (ТЗ, раздел 4).
# TODO: добавь в create_tables ещё 4 таблицы: bouquets, cart_items, orders, order_items.
# Напиши руками, не копируй, и пиши в своём стиле (строчные ключевые слова, табы).
# Подумай: в каком порядке их создавать, если одна ссылается на другую?
# Подумай: зачем в order_items своя колонка price?
# Подумай: в users есть колонка role, а в ТЗ админа узнают по ADMIN_ID. Что оставить?

import asyncpg

from config import DATABASE_URL


async def get_connection():
    return await asyncpg.create_pool(DATABASE_URL, max_size=5, min_size=2)


async def create_tables(pool):
    await pool.execute('''
        CREATE TABLE IF NOT EXISTS users (
            telegram_id BIGINT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            phone VARCHAR(20) NOT NULL,
            role VARCHAR(20) NOT NULL CHECK(role IN ('user', 'admin')) DEFAULT 'user',
            created_at TIMESTAMP NOT NULL DEFAULT NOW()
        );                   
    ''')
    
    