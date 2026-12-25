# Здесь все кнопки. Никакого SQL и message.answer().
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

# КВЕСТ 8 и 11: добавь сюда кнопки "My ads" и "Search".
# Один внутренний список = один ряд кнопок.
main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="New ad"), KeyboardButton(text="All ads")],
    ],
    resize_keyboard=True
)


# Уже твой код. Проверь себя: что попадёт в callback_data у объявления с id 7?
def ads_kb(ads):
    rows = []

    for ad in ads:
        text = f"{ad['title']} - {ad['price']} somoni"
        button = InlineKeyboardButton(
            text = text, callback_data=f"ad_{ad['id']}"
        )

        rows.append([button])

    return InlineKeyboardMarkup(inline_keyboard=rows)


# КВЕСТ 3
# TODO: cancel_kb: обычная клавиатура с одной кнопкой "Cancel".
# Сделай по образцу main_kb.

cancel_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Cancel")],
    ],
    resize_keyboard=True
)


# КВЕСТ 9 и 10
def my_ad_kb(ad_id):
    """Inline-кнопки под своим объявлением."""
    # TODO: кнопка Delete с callback_data вида delete_1
    # TODO (квест 10): рядом Change price, callback_data вида price_1
    pass
