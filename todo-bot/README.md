# TODO-бот — учебная заготовка

Это не готовый бот: функции содержат pass и подсказки TODO. Замени pass своим кодом.

Основа — таблица tasks из TODO App TZ. В отличие от консольного меню ТЗ здесь сообщения Telegram и обычная клавиатура, без inline-кнопок.

## Файлы

config.py — загрузка BOT_TOKEN и DATABASE_URL из .env.

db.py — соединение с PostgreSQL и создание таблицы tasks.

tasks_repo.py — добавление, чтение, изменение названия, отметка выполнения и удаление.

keyboards.py — обычная ReplyKeyboardMarkup. handlers.py — сообщения и связь с CRUD.

main.py — создание таблицы, подключение обработчиков и запуск polling.

## Порядок работы

Сначала допиши config.py и db.py, затем tasks_repo.py, клавиатуру, обработчики и main.py. Импорты и регистрацию фильтров тоже добавь сам.

Репозиторий получает готовый conn, не открывает его сам. Значения SQL передавай параметрами $1, $2 и т.д. В обработчиках закрывай соединение в finally.

## Сценарий сообщений

/start показывает клавиатуру. «Список» показывает задачи и их id. Остальные кнопки показывают формат ввода:

add Купить хлеб
task 1
edit 1 Купить молоко
done 1
delete 1

Это задуманный интерфейс, не готовая реализация. Проверяй пустые названия, длину до 200 символов, положительный id и отсутствие задачи.

## Подготовка

В папке todo-bot создай виртуальное окружение: python3 -m venv .venv

Активируй его: source .venv/bin/activate

Установи зависимости: pip install -r requirements.txt

Создай .env с BOT_TOKEN и DATABASE_URL для своей базы PostgreSQL. Не отправляй .env в Git. После заполнения заглушек запускай python main.py.

Схема ТЗ не хранит пользователя: все задачи общие. Используй учебного бота в личном чате; разделение задач по пользователям здесь не реализуется.

Подсказка: в каждой функции удали pass, перенеси тело на следующую строку и добавь отступ 4 пробела.

Скопируй .env.example в .env и замени примеры своими значениями. .env.example содержит только образец.

## Как связать PostgreSQL с Telegram-ботом

Telegram не подключается к БД напрямую: aiogram получает сообщение, обработчик вызывает репозиторий, а asyncpg выполняет SQL в PostgreSQL. Результат возвращается обработчику, который отвечает пользователю.

Ниже — вариант для текущей заготовки, а не уже реализованный код. В `db.py` функция `get_connection()` сейчас создаёт пул asyncpg, несмотря на своё имя; `create_tables(pool)` создаёт таблицу `tgtasks`. В SQL репозитория используй то же имя таблицы.

### 1. Настройки

Установи зависимости из `requirements.txt` и запусти PostgreSQL. В `.env` укажи `DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DBNAME` и токен бота. Текущий `config.py` читает токен как `TOKEN`, а не `BOT_TOKEN`, как написано выше: используй `TOKEN` или согласуй имя в конфигурации и `.env`. Не сохраняй настоящие пароли и токен в Git.

### 2. Пул и запуск

В `main.py` создай пул один раз при старте, создай таблицу, подключи router и передай пул в aiogram. Например, после реализации `router` в `handlers.py`:

```python
import asyncio
from aiogram import Bot, Dispatcher
from config import TOKEN, DATABASE_URL
import db
from handlers import router

async def main():
    if not TOKEN or not DATABASE_URL:
        raise RuntimeError("Укажи TOKEN и DATABASE_URL в .env")
    pool = await db.get_connection()
    try:
        await db.create_tables(pool)
        bot = Bot(token=TOKEN)
        try:
            dp = Dispatcher()
            dp.include_router(router)
            await dp.start_polling(bot, pool=pool)
        finally:
            await bot.session.close()
    finally:
        await pool.close()

if __name__ == "__main__":
    asyncio.run(main())
```

`pool=pool` передаёт объект через контекст aiogram: параметр обработчика должен называться `pool`. Пул закрывается при остановке, в том числе при ошибке. Не создавай новый пул на каждое сообщение.

### 3. Репозиторий и обработчик

В `tasks_repo.py` реализуй функции с готовым соединением `conn`; они не должны сами открывать или закрывать его. Например:

```python
async def get_all_tasks(conn):
    return await conn.fetch("SELECT id, title, is_done FROM tgtasks ORDER BY is_done, priority, id")

async def add_task(conn, title, description=None, priority=2):
    return await conn.fetchval("INSERT INTO tgtasks (title, description, priority) VALUES ($1, $2, $3) RETURNING id", title, description, priority)
```

В заготовке `add_task` сейчас принимает `pool`, а остальные функции — `conn`: для этого варианта приведи сигнатуры к `conn`. Параметры `$1`, `$2`, `$3` передаются отдельно от SQL, а не подставляются f-строкой. Остальные CRUD-функции реализуй аналогично: `fetchrow` для одной задачи и `execute` для изменения или удаления с проверкой результата.

В `handlers.py` создай `router` и зарегистрируй обработчики. Пример кнопки «Список»:

```python
from aiogram import F, Router
from aiogram.types import Message
import tasks_repo

router = Router()

@router.message(F.text == "Список")
async def show_tasks(message: Message, pool):
    async with pool.acquire() as conn:
        rows = await tasks_repo.get_all_tasks(conn)
    if not rows:
        await message.answer("Задач пока нет")
        return
    lines = []
    for row in rows:
        status = "готово" if row["is_done"] else "не готово"
        lines.append(f"{row['id']}. {row['title']} — {status}")
    await message.answer("\n".join(lines))
```

`async with pool.acquire()` берёт соединение из пула и возвращает его даже при ошибке; не закрывай его вручную. Для остальных команд проверяй ввод и аналогично вызывай функции репозитория.

Проверь добавление и список, перезапусти бота и убедись, что задача сохранилась. При ошибке проверь DATABASE_URL, доступность PostgreSQL и права на создание таблицы.