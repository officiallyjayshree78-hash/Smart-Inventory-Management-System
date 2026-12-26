def inventory_value(stock, cost):
    return stock * cost


def profit_per_unit(cost, price):
    return price - cost


def potential_profit(stock, cost, price):
    return stock * profit_per_unit(cost, price)


def profit_margin(cost, price):
    return round((price - cost) / price * 100, 2) if price else 0


def stock_status(stock, minimum):
    if stock == 0:
        return 'OUT OF STOCK'
    if stock <= minimum:
        return 'LOW STOCK'
    return 'AVAILABLE'


def total_inventory_value(products):
    return sum(inventory_value(p[3], p[4]) for p in products)
