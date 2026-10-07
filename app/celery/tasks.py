from celery import Celery

from app.celery.price_monitoring import PriceMonitor
from app.settings.config import REDIS_PORT, REDIS_HOST

app = Celery(
    "app.celery.tasks",
    broker=f"redis://{REDIS_HOST}:{REDIS_PORT}/0",
)
app.conf.beat_schedule = {
    "fetch_prices": {
        "task": "app.celery.tasks.fetch_all_prices",
        "schedule": 60.0,
    },
}


@app.task()
def monitoring_price(ticker):
    PriceMonitor().save_on_db(ticker)


@app.task(rate_limit="1/m")
def fetch_all_prices():
    tickets = ["btc_usd", "eth_usd"]
    for ticket in tickets:
        monitoring_price.delay(ticket)
