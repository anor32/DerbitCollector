from sqlalchemy import BigInteger
from sqlalchemy.orm import DeclarativeBase, Mapped
from sqlalchemy.testing.schema import mapped_column


class Base(DeclarativeBase):
    pass


class Currency(Base):
    __tablename__ = "currencies"
    id: Mapped[int] = mapped_column(primary_key=True)
    ticker: Mapped[str]
    price: Mapped[float]
    timestamp: Mapped[int] = mapped_column(BigInteger)
