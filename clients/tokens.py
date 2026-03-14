import aiohttp

from app.settings.config import DERBIT_ID, DERBIT_KEY

async def get_tokens():
    url = 'https://test.deribit.com/api/v2/public/auth'
    params = {'grant_type':'client_credentials',
              'client_id' : DERBIT_ID,
              'client_secret': DERBIT_KEY,
              }
    async with aiohttp.ClientSession() as session:
        async with session.get(url=url,params=params) as response:
            data = await response.json()
            access_token = data['result']['access_token']
            refresh_token =  data['result']['refresh_token']

            return access_token ,refresh_token
