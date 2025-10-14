from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_pay_keyboard(price: int):
    key = InlineKeyboardBuilder()
    key.button(text=f"Оплатите {price}", pay=True)
    key.button(text="🎁 Не показывать", callback_data="delete_message")
    key.adjust(1)

    return key.as_markup()
