from datetime import datetime, timedelta
from typing import TypeVar, Generic, Type
import logging
from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import selectinload
from sqlalchemy import func, delete
from . import Product, Category, Purchase, User, category
from .base import Base
from sqlalchemy import select
from .db_helper import db_helper

T = TypeVar("T", bound=Base)


class BaseDAO(Generic[T]):
    model: Type[T]

    @classmethod
    async def find_one_or_none(cls, filters: BaseModel):
        async with await db_helper.get_async_session() as session:
            filters_dict = filters.model_dump(exclude_unset=True)
            exm = select(cls.model).filter_by(**filters_dict)
            result = await session.execute(exm)
            return result.scalar_one_or_none()

    @classmethod
    async def get_all(cls):
        async with await db_helper.get_async_session() as session:
            try:
                logging.info("Получение всех категорий")
                exm = select(cls.model)
                result = await session.execute(exm)
                return result.scalars().all()
            except SQLAlchemyError as e:
                logging.error(e)

    @classmethod
    async def add(cls, filters: BaseModel):
        async with await db_helper.get_async_session() as session:
            filters_dict = filters.model_dump(exclude_unset=True)
            logging.info("Добавление новой записи")
            session.add(cls.model(**filters_dict))

            try:
                logging.info("Запись была успешно сохранена")
                await session.commit()
            except SQLAlchemyError as e:
                session.rollback()
                logging.error(f"SQLAlchemyError: {e}")
            return filters_dict

    @classmethod
    async def delete_by_id(cls, id: int):
        async with await db_helper.get_async_session() as session:
            try:
                logging.info(f"Товар с {id} удаляется")
                exm = delete(cls.model).where(cls.model.id == id)
                await session.execute(exm)
                await session.commit()

            except SQLAlchemyError as e:
                logging.error(e)


class UserDAO(BaseDAO[User]):
    model = User

    @classmethod
    async def get_products_by_filters(cls, telegram_id: int):
        async with await db_helper.get_async_session() as session:
            try:

                logging.info("Поиск покупок пользователя")
                exm = (
                    select(
                        func.sum(Purchase.price).label("total_price"),
                        func.count(Purchase.id).label("total_row"),
                    )
                    .join(User)
                    .where(User.telegram_id == telegram_id)
                )
                result = await session.execute(exm)
                res = result.first()

                if res is None:
                    return None

                my_dict = {
                    "total_price": res.total_price or 0,
                    "total_row": res.total_row or 0,
                }
                return my_dict

            except SQLAlchemyError as e:
                logging.error(f"SQLAlchemyError: {e}")

    @classmethod
    async def get_by_filters(cls, telegram_id: int):
        async with await db_helper.get_async_session() as session:
            try:
                exm = (
                    select(User)
                    .options(
                        selectinload(User.purchases).selectinload(Purchase.product)
                    )
                    .where(User.telegram_id == telegram_id)
                )

                result = await session.execute(exm)
                user = result.scalar_one_or_none()
                if user is None:
                    return None
                return user.purchases

            except SQLAlchemyError as e:
                logging.error(f"SQLAlchemyError: {e}")

    @classmethod
    async def get_statistics(cls):
        async with await db_helper.get_async_session() as session:
            try:
                logging.info("Получение статистики")
                exm = select(
                    func.count().label("total_users"),
                    func.count(User.created_at >= func.now() - timedelta(days=1)).label(
                        "new_day"
                    ),
                    func.count(User.created_at >= func.now() - timedelta(days=7)).label(
                        "new_week"
                    ),
                    func.count(
                        User.created_at >= func.now() - timedelta(days=30)
                    ).label("new_mounth"),
                )
                result = await session.execute(exm)
                res = result.first()
                stats = {
                    "total_users": res.total_users,
                    "new_day": res.new_day,
                    "new_week": res.new_week,
                    "new_mounth": res.new_mounth,
                }
                logging.info("Статистика учпешно получена")
                return stats
            except SQLAlchemyError as e:
                logging.error(f"SQLAlchemyError: {e}")


class ProductDAO(BaseDAO[Product]):
    model = Product


class CategoryDAO(BaseDAO[Category]):
    model = Category

    @classmethod
    async def get_category_product_by_id(cls, category_id: int):
        async with await db_helper.get_async_session() as session:
            try:
                logging.info("Поиск товаров в категории")
                exm = select(Product).where(Product.category_id == category_id)
                result = await session.execute(exm)
                products = result.scalars().all()
                if not products:
                    return None
                return products
            except SQLAlchemyError as e:
                logging.error(f"SQLAlchemyError: {e}")


class PurchaseDAO(BaseDAO[Purchase]):
    model = Purchase
