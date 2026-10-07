from sqlalchemy import Select

from app.api.schemas import (
    CurrencyPostSchema,
    CurrencyGetSchema,
    CurrencyFullDataSchema,
    CurrencyPricesSchema,
)
from app.db.models import Currency
from app.settings.db_conn import Session


class DbQueries:
    @staticmethod
    def create_currency(data: CurrencyPostSchema):
        with Session() as session:
            new_obj = Currency(**data.model_dump())
            session.add(new_obj)
            session.commit()

    @staticmethod
    def get_currency_full_data(ticker: str) -> CurrencyFullDataSchema | None:
        with Session() as session:
            objects = session.scalars(
                Select(Currency).where(Currency.ticker == ticker)
            ).all()
            currencies = []
            for currency in objects:
                schema = CurrencyGetSchema.model_validate(currency)
                currencies.append(schema)
            if currencies:
                return CurrencyFullDataSchema(currencies=currencies)
            return None

    @staticmethod
    def get_last_price_currency(ticker: str) -> CurrencyGetSchema | None:
        with Session() as session:
            last_price = session.scalar(
                Select(Currency)
                .where(Currency.ticker == ticker)
                .order_by(Currency.timestamp.desc())
                .limit(1)
            )
            if last_price:
                schema = CurrencyGetSchema.model_validate(last_price)
                return schema
            return None

    @staticmethod
    def get_price_currency(
        ticker: str, from_date: int, to_date: int
    ) -> CurrencyPricesSchema | None:
        with Session() as session:
            objects = session.scalars(
                Select(Currency)
                .where(Currency.ticker == ticker)
                .where(Currency.timestamp.between(from_date, to_date))
                .order_by(Currency.timestamp)
            ).all()
            prices = []

            for currency in objects:
                schema = CurrencyGetSchema.model_validate(currency)
                prices.append(schema)
            if prices:
                return CurrencyPricesSchema(prices=prices)
            return None
