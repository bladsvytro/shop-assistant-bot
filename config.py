"""Конфигурация бота-помощника интернет-магазина."""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Config:
    bot_token: str
    manager_chat_id: int | None     # куда пересылать обращения к оператору
    redis_url: str | None           # если задан — состояния в Redis, иначе in-memory
    webhook_url: str | None         # если задан — режим webhook (Render Web Service), иначе polling
    webhook_path: str
    port: int

    @property
    def use_webhook(self) -> bool:
        return bool(self.webhook_url)


def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN не задан.")
    raw = os.getenv("MANAGER_CHAT_ID", "").strip()
    try:
        mgr = int(raw) if raw else None
    except ValueError:
        mgr = None
    return Config(
        bot_token=token,
        manager_chat_id=mgr,
        redis_url=os.getenv("REDIS_URL", "").strip() or None,
        webhook_url=os.getenv("WEBHOOK_URL", "").strip() or None,
        webhook_path=os.getenv("WEBHOOK_PATH", "/webhook").strip() or "/webhook",
        port=int(os.getenv("PORT", "8080") or "8080"),
    )
