from pydantic import BaseModel


class UserSchemas(BaseModel):
    telegram_id: int
    first_name: str | None = None
    last_name: str | None = None
    username: str | None = None


class TelegramIDmodel(BaseModel):
    telegram_id: int


class ProductSchemas(BaseModel):
    name: str
    description: str
    price: int
    category_id: int
    hidden_content: str
