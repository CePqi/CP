from aiogram import Router, F
from aiogram.types import CallbackQuery

router = Router()


@router.callback_query(F.data == "inf_about_shop")
async def inf_about_shop(call: CallbackQuery):

    await call.answer(text="Об магазине")
    text = (
        "✨ Рады приветствовать вас в нашем обучающем магазине!\n\n"
        "🚀 Данный бот создан как практический пример для публикации на Хабре.\n\n"
        "‍💻 Автор проекта: Кирилл Гайдаренко\n\n"
        "🛍️ Здесь вы сможете узнать основы создания магазинов в Telegram, познакомиться с их возможностями и принципами работы с пользователями.\n\n"
        "💡 Этот проект идеально подойдёт для первого шага в разработке ботов и освоения электронной коммерции в Telegram.\n\n"
        "🔎 Исследуйте, открывайте новое и вдохновляйтесь идеями!\n\n"
    )
    if text not in call.message.text:
        await call.message.edit_text(text=text, reply_markup=call.message.reply_markup)
