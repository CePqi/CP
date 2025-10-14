from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.types import CallbackQuery, Message
from bot.Fsm import Fsm
from bot.dao import UserDAO, ProductDAO, CategoryDAO
from bot.inline_keyboards import (
    admin_keyb,
    admin_keyb2,
    admin_keyb3,
    admin_keyb4,
    admin_keyb5,
    admin_keyb6,
)
from bot.schemas import ProductSchemas

router = Router()


@router.callback_query(F.data == "admin_panel")
async def admin_panel(call: CallbackQuery):
    await call.message.edit_text(
        text="Вам разреген доступ в админ-панель. Выберите необходимое действие.",
        reply_markup=admin_keyb(),
    )


@router.callback_query(F.data == "stats")
async def admin_stats(call: CallbackQuery):
    await call.answer(text="Запрос на получение статистики...")
    stats = await UserDAO.get_statistics()
    text = (
        "📈 Статистика пользователей:\n\n"
        f"👥 Всего пользователей: {stats.get('total_users', 0)}\n"
        f"🆕 Новых за сегодня: {stats.get('new_day', 0)}\n"
        f"📅 Новых за неделю: {stats.get('new_week', 0)}\n"
        f"📆 Новых за месяц: {stats.get('new_mounth', 0)}\n\n"
        "ℹ️ Данные актуальны на текущий момент."
    )
    if text not in call.message.text:
        await call.message.edit_text(text=text, reply_markup=call.message.reply_markup)


@router.callback_query(F.data == "manage_goods")
async def crud_manage_goods(call: CallbackQuery):
    all_goods = await ProductDAO.get_all()
    await call.answer(text="Режим управления товарами")
    await call.message.edit_text(
        text=f"В данный момент в базе {len(all_goods)} товаров. Что будем делать?",
        reply_markup=admin_keyb2(),
    )


@router.callback_query(F.data == "delete")
async def delete_good_for_project(call: CallbackQuery):
    await call.answer(text="Режим удаления товаров")
    products = await ProductDAO.get_all()

    for product in products:
        product_id = product.id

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

        await call.message.answer(text=text, reply_markup=admin_keyb3(product_id))


@router.callback_query(F.data.startswith("delete_product_id_"))
async def delete_product(call: CallbackQuery):
    product_id = call.data.split("_")[3]
    await call.answer(text=f"Товар с айди {product_id}, был удален")

    await ProductDAO.delete_by_id(int(product_id))


@router.callback_query(F.data == "add_good")
async def add_good_for_project(call: CallbackQuery, state: FSMContext):
    await call.answer(text="Здесь можно добавить товар")
    await call.message.edit_text(
        text="Для начало укажите имя товара: ", reply_markup=admin_keyb4()
    )
    await state.set_state(Fsm.name)


@router.message(F.text, Fsm.name)
async def get_name_product(message: Message, state: FSMContext):

    await state.update_data(name=message.text)
    await message.answer(
        text="Теперь дайте короткое описание товару: ", reply_markup=admin_keyb4()
    )
    await state.set_state(Fsm.description)


@router.message(F.text, Fsm.description)
async def get_name_product(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    catalog_goods = await CategoryDAO.get_all()
    await message.answer(
        "Теперь выберите категорию товара: ", reply_markup=admin_keyb5(catalog_goods)
    )
    await state.set_state(Fsm.category_id)


@router.callback_query(F.data.startswith("product_id_"), Fsm.category_id)
async def get_category_id(call: CallbackQuery, state: FSMContext):
    category_id = call.data.split("_")[2]
    await state.update_data(category_id=int(category_id))
    await call.message.answer(
        text="Теперь введите цену товара: ", reply_markup=admin_keyb4()
    )
    await state.set_state(Fsm.price)


@router.message(Fsm.price)
async def get_price_product(message: Message, state: FSMContext):
    await state.update_data(price=message.text)
    await message.answer(
        text="Теперь введите текст который появится пользователю после покупки товара",
        reply_markup=admin_keyb4(),
    )
    await state.set_state(Fsm.hidden_content)


@router.message(Fsm.hidden_content)
async def get_hidden_content(message: Message, state: FSMContext):
    await state.update_data(hidden_content=message.text)
    data = await state.get_data()

    name = data.get("name", "отсутствует")
    description = data.get("description", "отсутствует")
    price = data.get("price", "отсутствует")
    category_id = data.get("category_id", "отсутствует")
    hidden_content = data.get("hidden_content", "отсутствует")

    text = (
        "<i>Проверьте, все ли корректно:</i>\n\n"
        f"<b>Название товара:</b> {name}\n"
        f"<b>Описание:</b>\n\n{description}\n\n"
        f"<b>Цена:</b> {price}\n"
        f"<b>Описание (закрытое):</b> {category_id}\n\n"
        f"<b>Категория:</b> {hidden_content}\n\n"
        "Товар без файла"
    )
    await message.answer(text=text, reply_markup=admin_keyb6())


@router.callback_query(F.data == "alright")
async def add_new_goods(call: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    await call.answer(text="Товар добавляется в базу")

    name = data.get("name", "отсутствует")
    description = data.get("description", "отсутствует")
    price = data.get("price", "отсутствует")
    category_id = data.get("category_id", "отсутствует")
    hidden_content = data.get("hidden_content", "отсутствует")

    await ProductDAO.add(
        ProductSchemas(
            name=name,
            description=description,
            price=int(price),
            category_id=int(category_id),
            hidden_content=hidden_content,
        )
    )
    await state.clear()
    await call.message.answer(
        text="Товар успешно был добавлен в базу данных", reply_markup=admin_keyb()
    )
