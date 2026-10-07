import asyncio
from app.api.schemas import CurrencyPostSchema
from app.db.queries import DbQueries
from clients.derbit import DerBitClient
import time


class PriceMonitor:
    def __init__(self):
        self.client = DerBitClient()

    async def _fetch_price(self, ticker):
        currency = await self.client.get_index_price(ticker)
        return currency

    def save_on_db(self, ticker):
        currency = asyncio.run(self._fetch_price(ticker))
        price = currency["result"]["index_price"]
        timestamp = int(time.time())
        schema = CurrencyPostSchema(price=price, ticker=ticker, timestamp=timestamp)

        DbQueries.create_currency(schema)
