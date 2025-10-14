from aiogram.fsm.state import StatesGroup, State


class Fsm(StatesGroup):
    name = State()
    description = State()
    price = State()
    category_id = State()
    hidden_content = State()
