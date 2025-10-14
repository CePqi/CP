from aiogram.utils.keyboard import InlineKeyboardBuilder


def catalog_keyb(catalog_goods):
    kb = InlineKeyboardBuilder()
    for good in catalog_goods:
        kb.button(text=good.category_name, callback_data=f"buy_product_id_{good.id}")
    kb.button(text="🏠 На главную", callback_data="home")
    kb.adjust(2)

    return kb.as_markup()


def catalog_buy_keyb():
    kb = InlineKeyboardBuilder()
    kb.button(text="✨ Купить", callback_data="starts_pay")
    kb.button(text="🎁 Не показывать", callback_data="delete_message")
    kb.adjust(2)

    return kb.as_markup()
