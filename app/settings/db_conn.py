from sqlalchemy import create_engine

from sqlalchemy.orm import declarative_base

from dotenv import load_dotenv
import os

from sqlalchemy.orm import sessionmaker

load_dotenv()
def get_db_url():
    SQL_DB_URL = (f"postgresql://{os.getenv('POSTGRESQL_USER')}"
                   f":{os.getenv('POSTGRESQL_PASSWORD')}"
                   f"@{os.getenv('POSTGRESQL_HOST')}:"
                  f"{os.getenv('POSTGRESQL_PORT')}"
                   f"/{os.getenv('POSTGRESQL_DATABASE')}")
    return SQL_DB_URL

def _get_start_engine():
    load_dotenv()
    server_url = (f"postgresql://{os.getenv('POSTGRESQL_USER')}"
                  f":{os.getenv('POSTGRESQL_PASSWORD')}"
                  f"@{os.getenv('POSTGRESQL_HOST')}:"
                  f"{os.getenv('POSTGRESQL_PORT')}"
                  f"/postgres")
    server_engine = create_engine(server_url, isolation_level="AUTOCOMMIT")
    return server_engine

engine = create_engine(get_db_url())
Session = sessionmaker(bind=engine)
Base = declarative_base()
