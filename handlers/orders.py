"""Отслеживание заказа по номеру + /myorders (по номеру телефона)."""
import re

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from states import Track
from keyboards import main_menu, cancel_kb, phone_request_kb, REMOVE
from data import get_order, orders_by_phone, status_text

router = Router(name="orders")

ORDER_RE = re.compile(r"^\d{5,6}$")   # номер заказа: только цифры, длина 5–6


def _order_card(number: str, o: dict) -> str:
    return (
        f"📦 <b>Заказ №{number}</b>\n"
        f"Статус: {status_text(o)}\n"
        f"Состав: {o['items']}\n"
        f"Сумма: {o['total']:,} ₽\n".replace(",", " ") +
        f"Обновлено: {o['updated']}"
    )


@router.message(Command("track"))
@router.message(F.text == "📦 Отследить заказ")
async def track_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Track.waiting_number)
    await message.answer("Введите <b>номер заказа</b> (5–6 цифр из СМС или письма):",
                         reply_markup=cancel_kb())


@router.message(Track.waiting_number, F.text)
async def track_number(message: Message, state: FSMContext) -> None:
    number = message.text.strip()
    if number == "↩️ Назад":
        await state.clear()
        await message.answer("Главное меню:", reply_markup=main_menu())
        return
    if not ORDER_RE.match(number):
        await message.answer("Номер заказа — это <b>5–6 цифр</b>. Попробуйте ещё раз, например 100245.")
        return
    order = get_order(number)
    if not order:
        await message.answer("Заказ с таким номером не найден. Проверьте номер или напишите оператору.")
        return
    await state.clear()
    await message.answer(_order_card(number, order), reply_markup=main_menu())


# ---- /myorders: простая авторизация по контакту ----
@router.message(Command("myorders"))
@router.message(F.text == "🧾 Мои заказы")
async def myorders_request(message: Message) -> None:
    await message.answer(
        "Чтобы показать ваши заказы, подтвердите номер телефона кнопкой ниже 👇",
        reply_markup=phone_request_kb(),
    )


@router.message(F.contact)
async def myorders_show(message: Message) -> None:
    phone = message.contact.phone_number
    orders = orders_by_phone(phone)
    if not orders:
        await message.answer("По вашему номеру заказов не найдено.", reply_markup=main_menu())
        return
    cards = "\n\n".join(_order_card(num, o) for num, o in orders)
    await message.answer(f"Ваши заказы:\n\n{cards}", reply_markup=main_menu())
