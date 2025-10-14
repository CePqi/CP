from aiogram import F, Router
from aiogram.types import CallbackQuery
from bot.dao import CategoryDAO
from bot.inline_keyboards import catalog_keyb
from bot.inline_keyboards.catalog_keyb import catalog_buy_keyb

router = Router()


@router.callback_query(F.data == "catalog")
async def get_catalog_products(call: CallbackQuery):

    await call.answer(text="Каталог")

    catalog_goods = await CategoryDAO.get_all()

    await call.message.edit_text(
        "Выберите категорию товаров.", reply_markup=catalog_keyb(catalog_goods)
    )


@router.callback_query(F.data.startswith("buy_product_id_"))
async def get_product_by_id(call: CallbackQuery):
    product_id = call.data.split("_")[3]

    products = await CategoryDAO.get_category_product_by_id(int(product_id))

    if products is None:
        await call.answer(text="В данной категории нет товаров")
    else:
        for product in products:
            text = (
                f"🔹<b>Название товара</b>: <i>{product.name}</i>\n\n"
                f"🔹<b>Цена: {product.price} ₽</b>\n\n"
                f"🔹<b>Описание:</b>\n<i>{product.description}</i>\n"
                "──────────────────────────\n"
            )
            await call.message.answer(text=text, reply_markup=catalog_buy_keyb())


@router.callback_query(F.data == "delete_message")
async def delete_message(call: CallbackQuery):
    await call.message.delete()
