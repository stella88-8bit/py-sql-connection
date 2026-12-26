# КВЕСТ 8 и 9. Команды администратора (ТЗ, раздел 7).
from aiogram import Router

router = Router()

# КВЕСТ 8. Образец (раскомментируй после квеста 1, когда появится ADMIN_ID):
# from aiogram import F
# from config import ADMIN_ID
# router.message.filter(F.from_user.id == ADMIN_ID)
# router.callback_query.filter(F.from_user.id == ADMIN_ID)
# Подумай: пока эти строки закомментированы, кто может пользоваться командами?

# TODO: /admin: список команд
# TODO: /add_bouquet: форма NewBouquet (title, category кнопкой, price, photo)
# TODO КВЕСТ 9: /orders, Accept, Decline, Delivered
