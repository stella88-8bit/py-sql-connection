# Telegram-бот на aiogram: отвечает на /start приветствием по имени.
# Запуск: python main.py    Остановка: Ctrl+C

# asyncio нужен, чтобы запустить асинхронную функцию main()
import asyncio

# Token лежит в config.py, а тот читает его из файла .env.
# Так секрет не попадает в код бота.
from config import Token

# Bot отправляет запросы в Telegram, Dispatcher раздаёт входящие сообщения функциям
from aiogram import Dispatcher, Bot

# фильтр, который пропускает только команду /start
from aiogram.filters import CommandStart

# Message: тип входящего сообщения.
# ReplyKeyboardMarkup и KeyboardButton нужны для кнопок под полем ввода,
# в этом файле они пока не используются.
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

# объект бота: через него идёт вся связь с Telegram
bot = Bot(Token)

# диспетчер: получает обновления и выбирает, какой handler вызвать
dp = Dispatcher()


# Декоратор регистрирует функцию ниже как handler:
# пришёл /start -> aiogram сам вызовет start()
@dp.message(CommandStart())
async def start(message: Message):
    # message.from_user: тот, кто написал боту; full_name: имя и фамилия
    name = message.from_user.full_name
    # answer отправляет ответ в тот же чат.
    # await: пока сообщение идёт по сети, бот может заниматься другими
    await message.answer(f"Hello, {name}")


async def main():
    # polling: бот постоянно спрашивает у Telegram, есть ли новые сообщения.
    # Эта строка работает, пока не остановишь программу.
    await dp.start_polling(bot)


# создаёт event loop, выполняет в нём main() и закрывает loop в конце
asyncio.run(main())
