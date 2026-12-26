# КВЕСТЫ 10-13. Отчёты. Подсказок мало.
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

from database.reports_repo import (
	top_rooms, rooms_without_reservations, expensive_rooms, best_clients,
)
from keyboards import reports_kb

router = Router()


# TODO: кнопка меню Reports -> 'Choose a report:' + reports_kb()
# TODO: 4 callback-обработчика: report_top, report_free, report_expensive, report_best
# Пусто -> 'No data yet.'. Тексты точно как в ТЗ (у Top 3 строки с номерами: enumerate).
# Напиши один обработчик сам, остальные три по его образцу.
