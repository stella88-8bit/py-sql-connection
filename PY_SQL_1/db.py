import asyncpg

from config import DATABASE_URL


async def get_connection():
    return await asyncpg.connect(DATABASE_URL)


async def create_tables(conn):
    await conn.execute('''
        create table if not exists students (
            id serial primary key,
            first_name varchar(100) not null,
            last_name varchar(100) not null,
            age int check (age > 17)
        )
    ''')