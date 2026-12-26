# КВЕСТ 6 и 7. Бронь и My reservations (Лекция 4, слайды 8-12; Лекция 3, слайд 49)
from aiogram import Router, F
from aiogram.filters import StateFilter
from aiogram.fsm.context import FSMContext
from aiogram.types import Message, CallbackQuery

from database.catalog_repo import get_room
from database.users_repo import get_user
from database.reservations_repo import add_reservation, get_reservations, cancel_reservation
from keyboards import cancel_kb, confirm_kb, main_kb, reservation_kb
from states import Reserve

router = Router()


# ---------- КВЕСТ 6 ----------
@router.callback_query(F.data.startswith('reserve_'))
async def reserve(callback: CallbackQuery, state: FSMContext, pool):
	# TODO фильтр: data начинается с reserve_
	# нет в users -> callback.answer('Please register first: /start'), return
	# state.update_data(room_id=...), set_state(Reserve.nights)
	# 'How many nights?' + cancel_kb(), callback.answer()
	user = await get_user(pool, callback.from_user.id)
	if not user:
		await callback.answer('Please register first: /start')
		return
	room_id = int(callback.data.split('_')[1])
	await state.update_data(room_id=room_id)
	await state.set_state(Reserve.nights)
	await callback.message.answer('How many nights?', reply_markup=cancel_kb())
	await callback.answer()


@router.message(Reserve.nights, F.text)
async def nights_step(message: Message, state: FSMContext, pool):
	# isdigit стоит первым: если это не число, int() уже не выполнится
	if not message.text.isdigit() or not 1 <= int(message.text) <= 14:
		await message.answer('Please write a number from 1 to 14.')
		return	# состояние не меняем, ждём новое число
	nights = int(message.text)
	await state.update_data(nights=nights)
	data = await state.get_data()
	room = await get_room(pool, data['room_id'])
	await message.answer(
		f"{room['title']}\n"
		f"Nights: {nights}\n"
		f"Total: {room['price'] * nights} somoni",
		reply_markup=confirm_kb(),
	)
	await state.set_state(Reserve.confirm)


# фильтр по состоянию: второе нажатие Confirm сюда уже не попадёт
@router.callback_query(Reserve.confirm, F.data == 'confirm')
async def confirm(callback: CallbackQuery, state: FSMContext, pool):
	data = await state.get_data()
	await state.clear()
	reservation_id = await add_reservation(pool, callback.from_user.id, data['room_id'], data['nights'])
	await callback.message.answer(f'Your reservation {reservation_id} is saved.', reply_markup=main_kb())
	await callback.answer()


# ---------- КВЕСТ 7 ----------
@router.message(StateFilter(None), F.text == 'My reservations')
async def my_reservations(message: Message, pool):
	reservations = await get_reservations(pool, message.from_user.id)
	if not reservations:
		await message.answer('You have no reservations.')
		return
	for r in reservations:	# каждая бронь отдельным сообщением
		kb = reservation_kb(r['id']) if r['status'] == 'new' else None
		await message.answer(
			f"Reservation {r['id']}: {r['title']}\n"
			f"Nights: {r['nights']}\n"
			f"Total: {r['total']} somoni\n"
			f"Status: {r['status']}",
			reply_markup=kb,
		)


@router.callback_query(F.data.startswith('res_cancel_'))
async def cancel_one(callback: CallbackQuery, pool):
	reservation_id = int(callback.data.split('_')[2])	# 'res', 'cancel', '15'
	if not await cancel_reservation(pool, reservation_id, callback.from_user.id):
		await callback.answer('This reservation is not new.')
		return
	await callback.message.edit_text(f'Reservation {reservation_id} is canceled.')
	await callback.answer()
