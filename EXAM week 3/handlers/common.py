# КВЕСТ 3. /start, Cancel, регистрация (Лекция 3, слайды 17-20; Лекция 4, слайды 8-13)
# Порядок в файле важен: start, потом cancel, потом шаги формы.
# У функций без декоратора @router... его добавляешь ты, иначе они не работают.
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove

from database.users_repo import get_user, add_user
from keyboards import main_kb, cancel_kb, city_kb
from states import Register

router = Router()


# Образец: спросили базу -> ответили -> включили состояние.
# Заработает, когда напишешь Register.name в states.py.
@router.message(CommandStart())
async def start(message: Message, state: FSMContext, pool):
	await state.clear()
	user = await get_user(pool, message.from_user.id)
	if user:
		await message.answer(f"Welcome back, {user['name']}!", reply_markup=main_kb())
		return
	await message.answer('Welcome to Pamir Hotel! What is your name?', reply_markup=cancel_kb())
	await state.set_state(Register.name)


# Стоит выше шагов формы, иначе слово Cancel запишется как имя.
@router.message(F.text == 'Cancel')
async def cancel(message: Message, state: FSMContext):
	current = await state.get_state()	# 'Register:name' или None
	await state.clear()
	if current and current.startswith('Register'):
		await message.answer('Canceled. Send /start to register.', reply_markup=ReplyKeyboardRemove())
		return
	await message.answer('Canceled.', reply_markup=main_kb())


# Два фильтра: нужное состояние И это текст (стикер сюда не попадёт).
@router.message(Register.name, F.text)
async def name_step(message: Message, state: FSMContext):
	if len(message.text) > 50:
		await message.answer('Too long. Maximum 50 letters.')
		return	# состояние не меняем, бот ждёт новое имя
	await state.update_data(name=message.text)
	await message.answer('Choose your city:', reply_markup=city_kb())
	await state.set_state(Register.city)


@router.callback_query(Register.city, F.data.startswith('city_'))
async def city_step(callback: CallbackQuery, state: FSMContext, pool):
	city = callback.data.split('_')[1]	# 'city_Dushanbe' -> 'Dushanbe'
	data = await state.get_data()
	name = data['name']
	# callback.from_user это человек, callback.message.from_user это сам бот
	await add_user(pool, callback.from_user.id, name, city)
	await state.clear()
	await callback.message.answer(f'Nice to meet you, {name}!', reply_markup=main_kb())
	await callback.answer()	# убирает «часики»
