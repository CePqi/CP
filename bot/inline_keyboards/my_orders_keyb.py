from aiogram.utils.keyboard import InlineKeyboardBuilder


def my_orders_keyb():
    kb = InlineKeyboardBuilder()
    kb.button(text="🗑️ Смотреть покупки", callback_data="look_goods")
    kb.button(text="🏠 На главную", callback_data="home")
    kb.adjust(1)
    return kb.as_markup()
