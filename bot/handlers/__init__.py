__all__ = (
    "start_router",
    "inf_about_shop",
    "catalog",
    "my_orders",
    "pay_stars",
    "admin_router",
)

from bot.handlers.start import router as start_router
from bot.handlers.inf_about_shop import router as inf_about_shop
from bot.handlers.catalog import router as catalog
from bot.handlers.my_orders import router as my_orders
from bot.handlers.pay_stars import router as pay_stars
from bot.handlers.admin import router as admin_router
