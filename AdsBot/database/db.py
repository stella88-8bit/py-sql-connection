# КВЕСТ 1. Фундамент (слайды 17, 18, 48)
# Задача файла: открыть pool и создать таблицы. Только это.
import logging

import asyncpg

from config import DATABASE_URL


async def create_pool():
    # Образец. Pool это несколько готовых соединений («кассы в супермаркете»).
    return await asyncpg.create_pool(DATABASE_URL, min_size=1, max_size=5)


async def create_tables(conn):
    # Первая таблица готова как образец.
    await conn.execute('''
        create table if not exists users (
            telegram_id bigint primary key,
            name varchar(100) not null
        );
    ''')
    # Подумай: почему bigint, а не int? (слайд 18)

    # TODO: вторым await conn.execute(...) создай таблицу ads:
    #   id          номер объявления, растёт сам
    #   user_id     кто продаёт: ссылка на users(telegram_id), тип такой же
    #   title       название, не длиннее 50 символов, обязательно
    #   price       целое число больше нуля, обязательно
    #   photo_id    file_id фотографии (длинный текст), обязательно

    await conn.execute('''
    create table if not exists ads (
    id serial primary key,
    user_id bigint not null,
    foreign key (user_id) references users(telegram_id),
    title varchar(50) not null,
    price int not null check (price > 0),
    photo_id text not null
    );'''
    )
    logging.info("Таблицы users и ads готовы")
