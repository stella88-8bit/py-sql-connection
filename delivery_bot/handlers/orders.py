# КВЕСТ 6. Checkout и My orders.
from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

router = Router()


@router.callback_query(F.data == 'checkout')
async def start_checkout(callback: CallbackQuery, state: FSMContext, pool):
	# TODO: корзина пустая? Иначе включи Checkout.address и спроси адрес.
	pass


# TODO: шаг address (до 200 символов) -> days_kb
# TODO: шаг day: callback day_2026-12-25, date.fromisoformat (ТЗ, раздел 10)
# TODO: шаг confirm: create_order, state.clear(), "Thank you! Your order number is 1."


@router.message(F.text == 'My orders')
async def my_orders(message: Message, pool):
	# TODO: "You have no orders." или каждый заказ отдельным сообщением
	pass

# КВЕСТ 10: Cancel order. КВЕСТ 11: Repeat.
