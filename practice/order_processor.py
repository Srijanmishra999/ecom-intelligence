
"""Process e-commerce orders using CSV, JSON and Python classes."""

import json
from pathlib import Path

from utils import load_orders

BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "orders_sample.csv"
JSON_PATH = BASE_DIR / "orders_sample.json"


class Order:
    """Represent an individual e-commerce order."""

    def __init__(self, order_id, product, quantity, unit_price):
        self.order_id = order_id
        self.product = product
        self.quantity = quantity
        self.unit_price = unit_price

    def total(self):
        """Calculate the total value of this order."""
        return self.quantity * self.unit_price


def main():
    assert Order("1", "mouse", 2, 25.0).total() == 50.0

    try:
        rows = load_orders(CSV_PATH)
    except FileNotFoundError:
        print(f"Error: CSV file not found: {CSV_PATH}")
        print("Put orders_sample.csv in the practice folder and run again.")
        raise SystemExit(1)
    except ValueError as error:
        print(f"Error: {error}")
        raise SystemExit(1)

    print(f"Loaded {len(rows)} orders from {CSV_PATH.name}")

    with open(JSON_PATH, mode="w", encoding="utf-8") as file:
        json.dump(rows, file, indent=2)

    print(f"Saved data to {JSON_PATH.name}")

    with open(JSON_PATH, mode="r", encoding="utf-8") as file:
        json_rows = json.load(file)

    print(f"Read {len(json_rows)} orders back from {JSON_PATH.name}")

    try:
        orders = [
            Order(
                row["order_id"],
                row["product"],
                row["quantity"],
                row["unit_price"]
            )
            for row in json_rows
        ]
    except KeyError as error:
        print(f"Error: the CSV is missing the column {error}")
        raise SystemExit(1)

    print("\nOrder totals:")

    for order in orders:
        print(f"  {order.order_id}  {order.product}: Rs. {order.total():.2f}")

    large_totals = [
        order.total()
        for order in orders
        if order.total() > 50
    ]

    print(f"\nTotals above Rs. 50: {large_totals}")
    print(f"Number of totals above Rs. 50: {len(large_totals)}")


if __name__ == "__main__":
    main()
