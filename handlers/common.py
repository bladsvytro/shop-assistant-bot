"""Базовые команды и навигация."""
from aiogram import Router, F
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from keyboards import main_menu

router = Router(name="common")


@router.message(CommandStart())
async def start(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer(
        f"👋 Здравствуйте, {message.from_user.first_name}!\n\n"
        "Я бот-помощник магазина <b>МаркетГо</b>. Помогу:\n"
        "• отследить заказ по номеру\n• ответить на частые вопросы\n"
        "• показать ваши заказы\n• связать с оператором\n\n"
        "Выберите действие 👇",
        reply_markup=main_menu(),
    )


@router.message(Command("help"))
async def help_cmd(message: Message) -> None:
    await message.answer(
        "Команды:\n/start — меню\n/track — отследить заказ\n/myorders — мои заказы\n"
        "Или пользуйтесь кнопками.",
        reply_markup=main_menu(),
    )


@router.message(F.text == "↩️ Назад")
async def back(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Главное меню:", reply_markup=main_menu())
