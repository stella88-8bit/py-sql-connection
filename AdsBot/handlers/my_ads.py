# КВЕСТЫ 8, 9, 10. Мои объявления. Не забудь подключить роутер в main.py!
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

router = Router()


# КВЕСТ 8
@router.message(F.text == "My ads")
async def my_ads(message: Message, pool):
    # TODO: get_user_ads. Пусто -> "You have no ads."
    # Иначе каждое объявление отдельным сообщением: "Bike - 900 somoni"
    # В квесте 9 добавишь reply_markup=my_ad_kb(ad["id"])
    pass


# КВЕСТ 9
@router.callback_query(F.data.startswith("delete_"))
async def delete(callback: CallbackQuery, pool):
    # TODO: delete_ad(conn, ad_id, callback.from_user.id)
    # True  -> callback.message.edit_text("The ad is deleted.")
    # False -> окно "This ad is already deleted."
    # Лог после действия: logging.info("Объявление %s удалено: %s", ad_id, ok)
    pass


# КВЕСТ 10
@router.callback_query(F.data.startswith("price_"))
async def ask_price(callback: CallbackQuery, state: FSMContext):
    # TODO: id объявления сохрани в состоянии (update_data),
    # включи ChangePrice.price, спроси "New price in somoni?" с cancel_kb.
    pass


# TODO: сам напиши декоратор и функцию save_price.
# Проверка цены такая же, как в new_ad.py.
# В конце: update_price, state.clear(), "The price is changed.", главное меню.
# Подумай: откуда взять ad_id?
