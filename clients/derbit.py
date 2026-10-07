import aiohttp

from clients.tokens import get_tokens


class DerBitClient:
    def __init__(self):
        self.access_token = None
        self.refresh_token = None
        self.base_url = "https://test.deribit.com/api/v2"
        self.headers = None

    async def ensure_tokens(self):
        if not self.access_token:
            self.access_token, self.refresh_token = await get_tokens()

    async def get_index_price(self, currency_name):
        params = {"index_name": currency_name}
        index_url = "/public/get_index_price"
        await self.ensure_tokens()
        self.headers = {"Authorization": f"Bearer {self.access_token}"}
        async with aiohttp.ClientSession() as session:
            async with session.get(
                url=self.base_url + index_url, params=params, headers=self.headers
            ) as resp:
                resp.raise_for_status()
                return await resp.json()
