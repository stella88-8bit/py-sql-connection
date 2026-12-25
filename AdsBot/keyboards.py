from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

main_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="New ad"), KeyboardButton(text="All ads")],
    ],
    resize_keyboard=True
)

def ads_kb(ads):
    rows = []

    for ad in ads:
        text = f"{ad['title']} - {ad['price']} somoni"
        button = InlineKeyboardButton(
            text = text, callback_data=f"ad_{ad['id']}"
        )

        rows.append([button])
    
    return InlineKeyboardMarkup(inline_keyboard=rows)