import psycopg2
from contextlib import contextmanager
from app.settings import settings

@contextmanager
def get_conn():
    conn = psycopg2.connect(
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        dbname=settings.DB_NAME,
    )
    try:
        yield conn
    finally:
        conn.close()
