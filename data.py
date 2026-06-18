"""Имитация бэкенда магазина: заказы в памяти (dict).

В реальном проекте здесь был бы запрос к API магазина или БД. Структура заказа:
номер → {status, items, total, phone, updated}.
"""
from __future__ import annotations

# Цепочка статусов и человекочитаемые подписи
STATUS_FLOW = {
    "assembling": "🛠 Собирается на складе",
    "shipped": "🚚 Передан в доставку",
    "delivered": "✅ Получен",
}

ORDERS: dict[str, dict] = {
    "100245": {"status": "shipped", "items": "Кроссовки Nike, 42 — 1 шт.", "total": 7990,
               "phone": "+79000000001", "updated": "сегодня, 11:20"},
    "100312": {"status": "assembling", "items": "Рюкзак городской — 1 шт.", "total": 3490,
               "phone": "+79000000002", "updated": "сегодня, 09:05"},
    "100190": {"status": "delivered", "items": "Наушники TWS — 1 шт.", "total": 2590,
               "phone": "+79000000001", "updated": "вчера, 18:40"},
}


def get_order(number: str) -> dict | None:
    return ORDERS.get(number)


def orders_by_phone(phone: str) -> list[tuple[str, dict]]:
    digits = "".join(c for c in phone if c.isdigit())[-10:]
    out = []
    for num, o in ORDERS.items():
        if "".join(c for c in o["phone"] if c.isdigit())[-10:] == digits:
            out.append((num, o))
    return out


def status_text(order: dict) -> str:
    return STATUS_FLOW.get(order["status"], order["status"])
