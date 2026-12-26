# Smart Inventory - verified backend revision 2
from datetime import datetime
from pathlib import Path

from database import DB, database, initialize_database
from validation import validate_product

LOG_FILE = Path(__file__).parent / 'logs' / 'activity.log'


class Inventory:
    def __init__(self, db_path=DB):
        self.db_path = db_path
        initialize_database(self.db_path)

    def activity_log(self, message):
        log_file = Path(self.db_path).parent / "logs" / "activity.log"
        log_file.parent.mkdir(parents=True, exist_ok=True)
        with open(log_file, 'a', encoding='utf-8') as file:
            file.write(f'{datetime.now()} | {message}\n')

    def add_product(self, product):
        validate_product(product)
        with database(self.db_path) as conn:
            conn.execute(
                'INSERT INTO products VALUES (?, ?, ?, ?, ?, ?, ?)',
                product
            )
        self.activity_log(f'Product added: {product[0]}')

    def get_products(self):
        with database(self.db_path) as conn:
            return conn.execute(
                'SELECT * FROM products ORDER BY product_id'
            ).fetchall()

    def update_stock(self, product_id, quantity):
        if type(quantity) is not int or quantity == 0:
            raise ValueError('Invalid quantity')
        with database(self.db_path) as conn:
            query = (
                'UPDATE products '
                'SET stock = stock + ? '
                'WHERE product_id = ? '
                'AND stock + ? >= 0'
            )
            result = conn.execute(query, (quantity, product_id, quantity))
            if result.rowcount == 0:
                raise ValueError('Product not found or insufficient stock')
        self.activity_log(f'Stock updated: {product_id} | {quantity}')

    def delete_product(self, product_id):
        with database(self.db_path) as conn:
            result = conn.execute(
                'DELETE FROM products WHERE product_id = ?', (product_id,)
            )
            if result.rowcount == 0:
                raise ValueError('Product not found')
        self.activity_log(f'Product deleted: {product_id}')
