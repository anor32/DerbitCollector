import os

from dotenv import load_dotenv

load_dotenv()
DERBIT_KEY = os.getenv('DERBIT_API_KEY')
DERBIT_ID = os.getenv('DERBIT_CLIENT_ID')