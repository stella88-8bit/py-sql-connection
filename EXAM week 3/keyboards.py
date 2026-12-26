# ВСЕ КНОПКИ ЗДЕСЬ (Лекция 3, слайды 36-44)
# Тексты кнопок точно как в ТЗ.
#
# Придуманные callback_data (используй их же в обработчиках):
#   city_Dushanbe     building_1     room_5     reserve_5     rate_5_4
#   confirm           res_cancel_15  report_top report_free   report_expensive report_best
from aiogram.types import (
	InlineKeyboardButton, InlineKeyboardMarkup, KeyboardButton, ReplyKeyboardMarkup,
)


# Образец reply-клавиатуры.
def cancel_kb():
	return ReplyKeyboardMarkup(
		keyboard=[[KeyboardButton(text='Cancel')]],
		resize_keyboard=True,
	)


# Образец inline-клавиатуры из списка: каждая кнопка в своём ряду.
def city_kb():
	rows = []
	for city in ['Dushanbe', 'Khujand', 'Bokhtar', 'Kulob']:
		rows.append([InlineKeyboardButton(text=city, callback_data=f'city_{city}')])
	return InlineKeyboardMarkup(inline_keyboard=rows)


def main_kb():
	# КВЕСТ 3. Reply, два ряда: Catalog | My reservations, потом Profile | Reports
	return ReplyKeyboardMarkup(
		keyboard=[
			[KeyboardButton(text='Catalog'), KeyboardButton(text='My reservations')],
			[KeyboardButton(text='Profile'), KeyboardButton(text='Reports')],
		],
		resize_keyboard=True,
	)


def buildings_kb(buildings):
	# КВЕСТ 4. Текст: Main House (4)
	rows = []
	for building in buildings:
		rows.append([InlineKeyboardButton(text=f'{building['title']} ({building['total']})', callback_data=f'building_{building['id']}')])

	return InlineKeyboardMarkup(inline_keyboard=rows)


def rooms_kb(rooms):
	# КВЕСТ 4. Текст: Double Room - 340 somoni
	rows = []
	for room in rooms:
		rows.append([InlineKeyboardButton(text=f'{room['title']} - {room['price']} somoni', callback_data = f'room_{room['id']}')])

	return InlineKeyboardMarkup(inline_keyboard=rows)


def card_kb(room_id):
	# КВЕСТ 5. Первый ряд Reserve, второй ряд пять кнопок оценки.
	rows = []
	for n in range(1, 6):
		rows.append(InlineKeyboardButton(text=str(n), callback_data=f'rate_{room_id}_{n}'))
	return InlineKeyboardMarkup(inline_keyboard=[
		[InlineKeyboardButton(text='Reserve', callback_data=f'reserve_{room_id}')],
		rows,
	])


def confirm_kb():
	# КВЕСТ 6. Одна inline-кнопка Confirm
	return InlineKeyboardMarkup(inline_keyboard=[
		[InlineKeyboardButton(text='Confirm', callback_data='confirm')]
	])


def reservation_kb(reservation_id):
	# КВЕСТ 7. В callback_data номер брони.
	return InlineKeyboardMarkup(inline_keyboard=[
		[InlineKeyboardButton(text='Cancel reservation', callback_data=f'res_cancel_{reservation_id}')],
	])


def reports_kb():
	# КВЕСТ 10. Top 3, No reservations, Expensive, Best clients
	pass
