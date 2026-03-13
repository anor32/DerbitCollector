from sqlalchemy import BigInteger
from sqlalchemy.orm import declarative_base, Mapped


class Base(declarative_base):
    pass


class Currency(Base):
    __tablename__ = "currencies"
    ticker:Mapped[str]
    price:Mapped[float]
    timestamp:Mapped[BigInteger]