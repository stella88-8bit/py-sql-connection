# Только сообщения aiogram 3: без callback-query, inline-кнопок и FSM.

# TODO: импортируй Router, F, CommandStart, Message, db, tasks_repo и main_keyboard.

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from tasks_repo import add_task, get_all_tasks, get_task, update_title, mark_done, delete_task
from keyboards import main_keyboard
from db import get_connection, create_tables

# TODO: создай Router и зарегистрируй фильтры ниже; подключи его в main.py.

router = Router()

# На каждый запрос к БД: connect_db(database_url), try/finally и close_db(conn).

# TODO: /start — приветствие, краткая инструкция и reply_markup=main_keyboard().

async def start(message):
    pass

# TODO: кнопка «Список» — get_all_tasks(conn); покажи id, название, статус.

# Если список пуст, сообщи об этом. Для значения database_url используй DI aiogram.

@router.message(F.text == 'Список')
async def show_tasks(message, database_url): pass

# TODO: кнопки «Добавить», «Изменить», «Готово», «Удалить», «Задача».

# Ответь примером текста: add название; edit id название; done id; delete id; task id.

async def prompt_action(message): pass

# TODO: фильтр текста add ; проверь непустой title до 200 символов, вызови add_task.

# description=None, priority=2; ответь с новым id или сообщи об ошибке.

async def handle_add(message, database_url): pass

# TODO: фильтр task ; разбери положительный id, вызови get_task; учти None.

async def handle_get(message, database_url): pass

# TODO: фильтр edit ; разбери id и новое название (split с maxsplit=2).

# Проверь id и title, вызови update_title; сообщи, найдена ли задача.

async def handle_edit(message, database_url): pass

# TODO: фильтр done ; проверь id, вызови mark_done и сообщи результат.

async def handle_done(message, database_url): pass

# TODO: фильтр delete ; проверь id, вызови delete_task и сообщи результат.

async def handle_delete(message, database_url): pass

# TODO: последним зарегистрируй обработчик неизвестного текста с подсказкой формата.

async def handle_unknown(message): pass