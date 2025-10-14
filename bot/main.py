import asyncio
import logging
from bot.config import settings
from bot.utils import bot, dp, app_handler
from aiohttp import web
from bot.handlers import (
    start_router,
    inf_about_shop,
    catalog,
    my_orders,
    pay_stars,
    admin_router,
)


def register_routers():
    dp.include_router(start_router)
    dp.include_router(inf_about_shop)
    dp.include_router(catalog)
    dp.include_router(my_orders)
    dp.include_router(pay_stars)
    dp.include_router(admin_router)


async def main():

    logging.basicConfig(level=logging.INFO)
    register_routers()
    await dp.start_polling(bot)
    # app = app_handler()
    # web.run_app(app, host=settings.HOST, port=settings.PORT)


if __name__ == "__main__":
    # main()
    asyncio.run(main())
