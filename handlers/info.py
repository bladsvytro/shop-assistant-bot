"""FAQ: inline-кнопки с вопросами и ответами."""
from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from keyboards import faq_kb, faq_back_kb
from faq import FAQ

router = Router(name="info")


@router.message(Command("faq"))
@router.message(F.text == "❓ Частые вопросы")
async def faq_menu(message: Message) -> None:
    await message.answer("Выберите вопрос:", reply_markup=faq_kb())


@router.callback_query(F.data == "faq:menu")
async def faq_back(call: CallbackQuery) -> None:
    await call.message.edit_text("Выберите вопрос:", reply_markup=faq_kb())
    await call.answer()


@router.callback_query(F.data.startswith("faq:"))
async def faq_answer(call: CallbackQuery) -> None:
    key = call.data.split(":", 1)[1]
    item = FAQ.get(key)
    if not item:
        await call.answer()
        return
    await call.message.edit_text(f"<b>{item['q']}</b>\n\n{item['a']}", reply_markup=faq_back_kb())
    await call.answer()
