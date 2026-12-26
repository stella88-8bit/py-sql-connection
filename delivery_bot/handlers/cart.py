# КВЕСТ 5. Корзина (ТЗ, раздел 6.3).
from aiogram import Router, F
from aiogram.types import Message, CallbackQuery

router = Router()


@router.callback_query(F.data.startswith('add_'))
async def add(callback: CallbackQuery, pool):
	# TODO: не зарегистрирован -> "Please register first: /start"
	# букет скрыт -> "This bouquet is not available."
	# иначе add_to_cart и всплывающий текст "Added! In the cart: N"
	pass


@router.message(F.text == 'Cart')
async def show_cart(message: Message, pool):
	# TODO: пусто -> "Your cart is empty."
	# Red roses x 2 = 300 somoni ... Total: 300 somoni + кнопки
	# Подумай: этот же текст нужен в Checkout. Сделай отдельную функцию.
	pass


# TODO: кнопка Clear
# КВЕСТ 10: кнопки - и +, сообщение меняется через edit_text
