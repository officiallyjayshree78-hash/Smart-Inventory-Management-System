import json
import re
from pathlib import Path

CONFIG = json.loads(Path(__file__).with_name('config.json').read_text(encoding='utf-8'))


def validate_product_id(product_id):
    return bool(re.fullmatch(CONFIG['product_id_pattern'], product_id))


def validate_product(product):
    pid, name, category, stock, cost, price, minimum = product
    if not validate_product_id(pid):
        raise ValueError('Use a product ID such as PRD001')
    if not name.strip():
        raise ValueError('Product name is required')
    if category not in CONFIG['categories']:
        raise ValueError('Invalid category')
    if any(type(v) is not int or v < 0 for v in (stock, cost, price, minimum)):
        raise ValueError('Values must be non-negative integers')
    return True
