import csv
import io
from pathlib import Path
from calculations import inventory_value, potential_profit, stock_status


def report_csv(products):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['Product ID', 'Product Name', 'Category', 'Stock', 'Inventory Value', 'Potential Profit', 'Status'])
    for p in products:
        # Prevent spreadsheet formula interpretation of user-entered names.
        name = "'" + p[1] if p[1].lstrip().startswith(('=', '+', '-', '@')) else p[1]
        writer.writerow([p[0], name, p[2], p[3], inventory_value(p[3], p[4]), potential_profit(p[3], p[4], p[5]), stock_status(p[3], p[6])])
    return output.getvalue()


def generate_report(products, destination=None):
    path = Path(destination) if destination else Path(__file__).parent / 'data' / 'inventory_report.csv'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(report_csv(products).encode('utf-8-sig'))
    return path


if __name__ == '__main__':
    from inventory import Inventory
    print(generate_report(Inventory().get_products()))
