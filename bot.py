"""Точка входа бота-помощника магазина.

Хранилище состояний: Redis (если задан REDIS_URL) или in-memory.
Режим: webhook (если задан WEBHOOK_URL, для Render Web Service) или long polling.
"""
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import load_config
from handlers import get_routers


def _make_storage(redis_url: str | None):
    if redis_url:
        from aiogram.fsm.storage.redis import RedisStorage
        logging.info("FSM storage: Redis")
        return RedisStorage.from_url(redis_url)
    logging.info("FSM storage: in-memory")
    return MemoryStorage()


async def _run_polling(bot: Bot, dp: Dispatcher) -> None:
    await bot.delete_webhook(drop_pending_updates=True)
    logging.info("Режим: long polling")
    await dp.start_polling(bot)


async def _run_webhook(bot: Bot, dp: Dispatcher, config) -> None:
    from aiohttp import web
    from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application

    await bot.set_webhook(f"{config.webhook_url}{config.webhook_path}",
                          drop_pending_updates=True)
    app = web.Application()
    app.router.add_get("/health", lambda _r: web.Response(text="ok"))
    SimpleRequestHandler(dispatcher=dp, bot=bot).register(app, path=config.webhook_path)
    setup_application(app, dp, bot=bot)
    logging.info("Режим: webhook на %s%s (порт %s)", config.webhook_url, config.webhook_path, config.port)
    runner = web.AppRunner(app)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", config.port).start()
    await asyncio.Event().wait()   # держим процесс


async def main() -> None:
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    config = load_config()

    bot = Bot(token=config.bot_token, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher(storage=_make_storage(config.redis_url))
    dp["config"] = config
    dp.include_routers(*get_routers())

    if config.use_webhook:
        await _run_webhook(bot, dp, config)
    else:
        await _run_polling(bot, dp)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Бот остановлен.")
