from pydantic import BaseModel, ConfigDict


class CurrencyPostSchema(BaseModel):
    ticker: str
    price: float
    timestamp: int


class CurrencyGetSchema(CurrencyPostSchema):
    id: int

    model_config = ConfigDict(from_attributes=True)


class CurrencyFullDataSchema(BaseModel):
    currencies: list[CurrencyGetSchema]


class CurrencyPricesSchema(BaseModel):
    prices: list[CurrencyGetSchema]
