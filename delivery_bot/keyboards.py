from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


send_phone_keyboard = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text='Send phone', request_contact=True)]]
)


# КВЕСТ 2
# TODO: main_kb с кнопками Catalog, Cart, My orders, Profile (подумай про ряды)
# TODO: cancel_kb с одной кнопкой Cancel
# Подумай: в ТЗ телефон пишут текстом. Нужна ли send_phone_keyboard?


# КВЕСТ 4. Образец inline-клавиатуры (импортируй InlineKeyboardMarkup и InlineKeyboardButton сам,
# когда раскомментируешь):
#
# def categories_kb():
# 	rows = []
# 	for category in ['Roses', 'Tulips', 'Mixed']:
# 		rows.append([InlineKeyboardButton(text=category, callback_data=f'cat_{category}')])
# 	return InlineKeyboardMarkup(inline_keyboard=rows)
#
# TODO квест 4: bouquets_kb(bouquets), card_kb(bouquet_id)
# TODO квест 5: cart_kb (Clear, Checkout)
# TODO квест 6: days_kb (ближайшие 3 дня, с завтра), confirm_kb
# TODO квест 8: кнопка Hide в карточке только для администратора
# TODO квест 9: кнопки заказа Accept / Decline, потом Delivered
# TODO квест 10: - и + в корзине, Cancel order
# TODO квест 11: Repeat
