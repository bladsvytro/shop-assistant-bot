"""Клавиатуры помощника магазина."""
from aiogram.types import ReplyKeyboardMarkup, InlineKeyboardMarkup, ReplyKeyboardRemove
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

from faq import FAQ


def main_menu() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text="📦 Отследить заказ")
    kb.button(text="❓ Частые вопросы")
    kb.button(text="🧾 Мои заказы")
    kb.button(text="🧑‍💻 Оператор")
    kb.adjust(2, 2)
    return kb.as_markup(resize_keyboard=True, input_field_placeholder="Чем помочь?")


def faq_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    for key, item in FAQ.items():
        kb.button(text=item["q"], callback_data=f"faq:{key}")
    kb.adjust(1)
    return kb.as_markup()


def faq_back_kb() -> InlineKeyboardMarkup:
    kb = InlineKeyboardBuilder()
    kb.button(text="↩️ К вопросам", callback_data="faq:menu")
    return kb.as_markup()


def phone_request_kb() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text="📲 Поделиться номером", request_contact=True)
    kb.button(text="↩️ Назад")
    kb.adjust(1)
    return kb.as_markup(resize_keyboard=True, one_time_keyboard=True)


def cancel_kb() -> ReplyKeyboardMarkup:
    kb = ReplyKeyboardBuilder()
    kb.button(text="↩️ Назад")
    return kb.as_markup(resize_keyboard=True, one_time_keyboard=True)


REMOVE = ReplyKeyboardRemove()
