import sqlite3
from pathlib import Path
from contextlib import contextmanager

DB = Path(__file__).parent / "inventory.db"


@contextmanager
def database(db_path=DB):
    conn = sqlite3.connect(db_path)
    try:
        with conn:
            yield conn
    finally:
        conn.close()


def initialize_database(db_path=DB):
    with database(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                stock INTEGER CHECK(stock >= 0),
                cost INTEGER CHECK(cost >= 0),
                price INTEGER CHECK(price >= 0),
                min_stock INTEGER CHECK(min_stock >= 0)
            )
        """)


if __name__ == "__main__":
    initialize_database()
    print("DATABASE CONNECTED SUCCESSFULLY")
