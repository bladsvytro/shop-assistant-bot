"""FSM-состояния помощника магазина."""
from aiogram.fsm.state import State, StatesGroup


class Track(StatesGroup):
    waiting_number = State()   # ждём номер заказа


class Support(StatesGroup):
    waiting_message = State()  # ждём сообщение для оператора
