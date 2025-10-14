from aiogram import Router, F
from aiogram.enums import ContentType
from aiogram.types import (
    CallbackQuery,
    LabeledPrice,
    PreCheckoutQuery,
    Message,
)

from bot.config import settings
from bot.inline_keyboards.pay_stars_keyb import get_pay_keyboard
from bot.utils import bot

router = Router()


@router.callback_query(F.data == "starts_pay")
async def pay_stars(call: CallbackQuery, price: int = 1):

    await bot.send_invoice(
        chat_id=call.message.chat.id,
        title=f"Оплатите {price} звезд",
        description="Оплатите товар",
        payload="stars",
        provider_token="",
        currency="XTR",
        prices=[LabeledPrice(label=f"Оплата {price} звезд", amount=1)],
        reply_markup=get_pay_keyboard(price=price),
    )
    for admin in settings.ADMINS_ID:
        await bot.send_message(
            chat_id=admin, text=f"пользователь {call.message.from_user.id} купил товар"
        )


async def succes_paym(user_id, telegram_payment_charge_id):
    await bot.refund_star_payment(
        user_id=user_id, telegram_payment_charge_id=telegram_payment_charge_id
    )


@router.pre_checkout_query(lambda query: True)
async def checkout_query(query: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(query.id, ok=True)


@router.message(F.content_type == ContentType.SUCCESSFUL_PAYMENT)
async def success_payment(message: Message):
    payment_infp = message.successful_payment
    user_id = message.from_user.id
    payment_id = payment_infp.telegram_payment_charge_id
    await succes_paym(user_id, payment_id)
