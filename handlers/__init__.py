"""Сбор роутеров."""
from aiogram import Router

from . import orders, info, support, common


def get_routers() -> list[Router]:
    # FSM-роутеры (orders, support) и FAQ — до общего common.
    return [orders.router, info.router, support.router, common.router]
