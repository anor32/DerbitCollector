import os

from dotenv import load_dotenv

load_dotenv()
DERBIT_KEY = os.getenv("DERBIT_API_KEY")
DERBIT_ID = os.getenv("DERBIT_CLIENT_ID")
REDIS_HOST = os.getenv(
    "REDIS_HOST", "redis"
)  # docker / localhost для локального запуска
REDIS_PORT = os.getenv("REDIS_PORT", "6379")
