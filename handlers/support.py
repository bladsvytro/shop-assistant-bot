"""Связь с оператором: пользователь пишет сообщение → пересылаем менеджеру с контактом."""
import logging

from aiogram import Router, F, Bot
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from config import Config
from states import Support
from keyboards import main_menu, cancel_kb

log = logging.getLogger(__name__)
router = Router(name="support")


@router.message(Command("operator"))
@router.message(F.text == "🧑‍💻 Оператор")
async def operator_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Support.waiting_message)
    await message.answer(
        "Опишите вопрос одним сообщением — передам оператору, он ответит вам в личке.",
        reply_markup=cancel_kb(),
    )


@router.message(Support.waiting_message, F.text)
async def operator_forward(message: Message, state: FSMContext, bot: Bot, config: Config) -> None:
    if message.text.strip() == "↩️ Назад":
        await state.clear()
        await message.answer("Главное меню:", reply_markup=main_menu())
        return
    await state.clear()

    username = f"@{message.from_user.username}" if message.from_user.username else "—"
    if config.manager_chat_id:
        text = (
            "🆘 <b>Обращение к оператору</b>\n\n"
            f"От: {message.from_user.full_name} ({username}, id {message.from_user.id})\n\n"
            f"Сообщение:\n{message.text}"
        )
        try:
            await bot.send_message(config.manager_chat_id, text)
            await message.answer("✅ Передал оператору! Он свяжется с вами в ближайшее время.",
                                 reply_markup=main_menu())
            return
        except Exception as e:  # noqa: BLE001
            log.error("Не удалось переслать обращение: %s", e)
    await message.answer(
        "✅ Ваше обращение зарегистрировано! Оператор скоро ответит.",
        reply_markup=main_menu(),
    )
