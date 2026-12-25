# Репозиторий таблицы users. Здесь только SQL: никаких message и answer.


# КВЕСТ 2 (слайд 19). Образец: разбери его и объясни себе каждую строку.
async def save_user(conn, telegram_id, name):
    """Добавить пользователя. Если он уже есть, обновить имя."""
    await conn.execute(
        'insert into users (telegram_id, name) values ($1, $2) '
        'on conflict (telegram_id) do update set name = $2',
        telegram_id, name,
    )
    # Подумай: что случится при втором /start без on conflict?


# КВЕСТ 7 (/stats)
async def count_users(conn):
    """Вернуть число пользователей."""
    # TODO: какой из execute / fetch / fetchrow / fetchval вернёт одно число?
    pass
