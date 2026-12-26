# КВЕСТ 2. Таблица users. Две функции ниже уже работают: это твой образец.
# TODO: в ТЗ файл называется users_repo.py, а функции get_user и add_user (раздел 6.4).
# Переименуй и поправь импорты в handlers/common.py.
# Переименование: правый клик по файлу в VS Code -> Rename.


async def get_user_by_telegram_id(pool, telegram_id):
    user = await pool.fetchrow(
        'SELECT * FROM users WHERE telegram_id = $1',
        telegram_id
    )
    return user


async def register_user(pool, telegram_id, name, phone, role='user'):
    return await pool.execute(
        '''
            INSERT INTO users (telegram_id, name, phone, role)
            VALUES ($1, $2, $3, $4)
        ''',
        telegram_id, name, phone, role
    )
    