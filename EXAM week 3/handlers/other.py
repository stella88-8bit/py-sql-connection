# КВЕСТ 3. Всё непонятное. Подключается ПОСЛЕДНИМ (Лекция 4, слайд 27).
from aiogram import Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

router = Router()


# Без фильтров: ловит всё, что не поймали раньше.
@router.message()
async def unknown_message(message: Message, state: FSMContext):
	if await state.get_state():
		await message.answer('Please answer the question above or press Cancel.')
		return
	await message.answer('I do not understand. Send /start')


@router.callback_query()
async def unknown_button(callback: CallbackQuery):
	await callback.answer('This button does not work now.')
