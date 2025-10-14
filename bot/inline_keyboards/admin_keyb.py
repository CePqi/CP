from aiogram.utils.keyboard import InlineKeyboardBuilder


def admin_keyb():
    kb = InlineKeyboardBuilder()
    kb.button(text="📊 Статистика", callback_data="stats")
    kb.button(text="🎁 Управлять товарами", callback_data="manage_goods")
    kb.button(text="🏠 На главную", callback_data="home")

    kb.adjust(2)

    return kb.as_markup()


def admin_keyb2():
    kb = InlineKeyboardBuilder()
    kb.button(text="➕ Добавить товар", callback_data="add_good")
    kb.button(text="🗑️ Удалить товар", callback_data="delete")
    kb.button(text="Админ панель", callback_data="admin_panel")
    kb.button(text="🏠 На главную", callback_data="home")

    kb.adjust(2)
    return kb.as_markup()


def admin_keyb3(product_id: int):
    kb = InlineKeyboardBuilder()
    kb.button(text="🗑️ Удалить", callback_data=f"delete_product_id_{product_id}")
    kb.button(text="Админ панель", callback_data="admin_panel")
    kb.button(text="🎁 Не показывать", callback_data="delete_message")

    kb.adjust(2)
    return kb.as_markup()


def admin_keyb4():
    kb = InlineKeyboardBuilder()
    kb.button(text="Назад", callback_data="manage_goods")
    kb.adjust()
    return kb.as_markup()


def admin_keyb5(catalog_goods):
    kb = InlineKeyboardBuilder()
    for good in catalog_goods:
        kb.button(text=good.category_name, callback_data=f"product_id_{good.id}")
    kb.button(text="Назад", callback_data="manage_goods")
    kb.adjust(2)

    return kb.as_markup()


def admin_keyb6():
    kb = InlineKeyboardBuilder()
    kb.button(text="Верно", callback_data="alright")
    kb.button(text="Назад", callback_data="manage_goods")
    kb.adjust()
    return kb.as_markup()
