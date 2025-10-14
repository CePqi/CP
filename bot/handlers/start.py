from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from bot.dao import UserDAO
from bot.inline_keyboards import start_keyb
from bot.schemas import UserSchemas, TelegramIDmodel

router = Router()


@router.message(CommandStart())
async def get_start_message(message: Message):
    await message.delete()

    user_info = await UserDAO.find_one_or_none(
        TelegramIDmodel(telegram_id=message.from_user.id)
    )

    if not user_info:

        text = "Благодарим за регистрацию! Теперь выберите необходимые действие."

        await UserDAO.add(
            UserSchemas(
                telegram_id=message.from_user.id,
                first_name=message.from_user.first_name,
                last_name=message.from_user.last_name,
                username=message.from_user.username,
            )
        )
        await message.answer(text=text, reply_markup=start_keyb(message.from_user.id))
    else:
        text = f"Добрый день {message.from_user.first_name}. Выберите необходимые действие."
        await message.answer(text=text, reply_markup=start_keyb(message.from_user.id))


@router.callback_query(F.data == "home")
async def return_by_main(call: CallbackQuery):
    await call.answer("Главное меню")

    await call.message.edit_text(
        f"👋 Привет, {call.from_user.full_name}! Выберите необходимое действие",
        reply_markup=start_keyb(call.from_user.id),
    )
