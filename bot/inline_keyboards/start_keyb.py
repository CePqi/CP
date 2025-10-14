from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.config import settings


def start_keyb(id: int):
    kb = InlineKeyboardBuilder()
    kb.button(text="👤Мои покупки", callback_data="my_goods")
    kb.button(text="🛍️Каталог", callback_data="catalog")
    kb.button(text="ℹ️О магазине", callback_data="inf_about_shop")
    kb.button(
        text="✨Поддержать автора",
        url="https://t.me/tribute/app?startapp=deLN",
    )
    if id ==settings.ADMIN_ID:
        kb.button(text="Админ панель", callback_data="admin_panel")

    kb.adjust(1)

    return kb.as_markup()
