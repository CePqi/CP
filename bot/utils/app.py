import logging
from aiogram.types import Update
from aiohttp import web
from bot.config import settings
from .utils_bot import dp, bot


async def on_startup(app):
    url: str = f"{settings.WEBHOOK_NGROK}{settings.WEBHOOK_PATH}"

    logging.info(f"Запуск вебхука на {url}")
    await bot.set_webhook(url=url)


async def on_shutdown(app):
    await bot.delete_webhook(drop_pending_updates=True)
    await bot.session.close()
    logging.error("Приложение было остановлено")


async def handle_webhook(request: web.Request):
    try:
        update = Update(**await request.json())
        await dp.feed_update(bot, update)
        return web.Response(status=200)
    except Exception as e:
        return web.Response(status=500)


async def app_handler():
    app = web.Application()

    app.router.add_post(f"{settings.WEBHOOK_PATH}", handle_webhook)

    app.on_startup.append(on_startup)
    app.on_shutdown.append(on_shutdown)

    return app
