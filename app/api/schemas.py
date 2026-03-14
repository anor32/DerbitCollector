from pydantic import BaseModel


class CurrencyPostSchema(BaseModel):
    ticker:str
    price:float
    timestamp:int


class CurrencyGetSchema(CurrencyPostSchema):
    id: int

class CurrencyFullDataSchema(BaseModel):
     currencies :list[CurrencyGetSchema]


class CurrencyPricesSchema(BaseModel):
    prices:list[CurrencyGetSchema]