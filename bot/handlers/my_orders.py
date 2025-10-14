from aiogram import F, Router
from aiogram.types import CallbackQuery
from bot.dao import UserDAO
from bot.inline_keyboards import my_orders_keyb


router = Router()


@router.callback_query(F.data == "my_goods")
async def get_orders_by_user(call: CallbackQuery):

    await call.answer(text="Ваши товары")

    user_info = await UserDAO.get_products_by_filters(telegram_id=call.from_user.id)

    if user_info["total_row"] == 0:

        text = (
            "👤 <b>У вас пока нет покупок.</b>\n"
            "Откройте каталог и выберите что-нибудь интересное!"
        )
        await call.message.edit_text(text=text, reply_markup=call.message.reply_markup)
    else:
        text = (
            "Ваш профиль:\n\n"
            f"Количество покупок: {user_info['total_row']}\n\n"
            f"Общая сумма: {user_info['total_price']}\n\n"
            "Хотите посмотреть детали ваших покупок?"
        )
        await call.message.edit_text(text=text, reply_markup=my_orders_keyb())


@router.callback_query(F.data == "look_goods")
async def look_goods_by_user(call: CallbackQuery):
    purchases_info = await UserDAO.get_by_filters(call.from_user.id)

    for purchase in purchases_info:
        product = purchase.product

        text = (
            "📌 <b>Информация о вашем товаре</b>\n"
            "──────────────────────────\n"
            f"🔹<b>Название</b>: <i>{product.name}</i>\n"
            f"🔹<b>Описание:</b>\n<i>{product.description}</i>\n"
            f"🔹<b>Цена: {product.price} ₽</b>\n"
            f"🔹<b>Закрытый описание</b>:\n<i>{product.hidden_content}</i>\n"
            "──────────────────────────\n"
            "⚠️ Товар не содержит файлов\n\n"
        )
        await call.message.answer(text=text)
