from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Text, Integer, ForeignKey
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .category import Category
    from .purchase import Purchase

from .base import Base


class Product(Base):
    __tablename__ = "products"

    name: Mapped[str] = mapped_column(Text)
    description: Mapped[str] = mapped_column(Text)
    price: Mapped[int] = mapped_column(Integer)
    category_id: Mapped[int] = mapped_column(Integer, ForeignKey("categories.id"))
    hidden_content: Mapped[str] = mapped_column(Text)

    category: Mapped["Category"] = relationship("Category", back_populates="products")
    purchases: Mapped["Purchase"] = relationship(
        "Purchase", back_populates="product", cascade="all, delete-orphan"
    )
