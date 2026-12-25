# Репозиторий таблицы ads. Здесь только SQL.
# Шпаргалка:
#   execute  -> ничего не читаем, получаем строку вида 'DELETE 1'
#   fetch    -> много строк (список)
#   fetchrow -> одна строка или None
#   fetchval -> одно значение


# КВЕСТ 3 (слайд 46)
async def add_ad(conn, user_id, title, price, photo_id):
    """Сохранить объявление и вернуть его id."""
    # TODO: insert ... values ($1, ...) returning id
    return await conn.fetchval(
        '''
insert into ads (user_id, title, price, photo_id)
values ($1, $2, $3, $4) returning id''',
        user_id,
        title,
        price,
        photo_id
    )


# КВЕСТ 4 (слайд 46)
async def get_last_ads(conn, limit=10):
    """Самые новые объявления: id, title, price."""
    # TODO: как отсортировать, чтобы новые были сверху? Как ограничить количество?
    pass


async def get_ad(conn, ad_id):
    """Одно объявление с именем продавца (seller) или None."""
    # TODO: нужен join ads и users. Колонки: title, price, photo_id, u.name as seller
    pass


# КВЕСТ 7 (/stats)
async def count_ads(conn):
    """Вернуть число объявлений."""
    pass


# КВЕСТ 8 (My ads)
async def get_user_ads(conn, user_id):
    """Все объявления одного пользователя."""
    pass


# КВЕСТ 9 (Delete)
async def delete_ad(conn, ad_id, user_id):
    """Удалить СВОЁ объявление. Вернуть True или False."""
    # TODO: два условия в where.
    # Подсказка: status = await conn.execute(...) и сравни status со строкой.
    pass


# КВЕСТ 10 (Change price)
async def update_price(conn, ad_id, user_id, price):
    """Изменить цену своего объявления. Вернуть True или False."""
    pass


# КВЕСТ 11 (Search)
async def search_ads(conn, word):
    """Объявления, в названии которых есть word. Регистр не важен."""
    # TODO: ilike. Подумай, как добавить % вокруг $1 (в SQL строки склеивает ||).
    pass
