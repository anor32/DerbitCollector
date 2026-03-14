from typing import Annotated

from fastapi import APIRouter, HTTPException, Query

from app.api.schemas import CurrencyFullDataSchema, CurrencyPricesSchema
from app.db.queries import DbQueries

router = APIRouter()


@router.get('/currency')
async def get_all_currency_data(ticker:Annotated[str,Query(pattern='^[a-zA-Z_]+$')]) -> CurrencyFullDataSchema:
    result = DbQueries.get_currency_full_data(ticker)
    if not result:
        raise HTTPException(status_code=404, detail='object not found in base')
    return result


@router.get('/currency/last_price')
async def get_last_date(ticker:Annotated[str, Query(pattern='^[a-zA-Z_]+$')]):
    result = DbQueries.get_last_price_currency(ticker=ticker)
    if not result:
        raise HTTPException(status_code=404, detail='object not found in base')
    return result


@router.get('/currency/prices/filter')
async def get_currency_prices(ticker:Annotated[str, Query(pattern="^[a-zA-Z_]+$")],
                              from_date: int,
                              to_date: int) -> CurrencyPricesSchema:
    result = DbQueries.get_price_currency(ticker=ticker, from_date=from_date, to_date=to_date)
    if not result:
        raise HTTPException(status_code=404, detail='object not found in base')
    return result
