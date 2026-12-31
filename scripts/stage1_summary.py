"""Calculate revenue metrics from an e-commerce orders CSV file.

Usage (from the project root):
    python scripts/stage1_summary.py
    python scripts/stage1_summary.py data/test_orders.csv
"""

# Manually calculated answers for data/test_orders.csv:
#   Row revenues:   1000 + 1000 + 2000 + 500 + 2500
#   Total revenue:  7000.00
#   Unique orders:  4 (T001 appears on two rows)
#   AOV:            7000 / 4 = 1750.00
#   Top products:   Webcam 2500, Headphones 2000,
#                   Mouse 1500 (1000 + 500), Keyboard 1000
#   Monthly sales:  2026-01: 2000, 2026-02: 2500, 2026-03: 2500

import argparse
import csv
import json
import math
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

# This file is in scripts/, so the project root is one level above it.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INPUT = PROJECT_ROOT / "data" / "sample_orders.csv"
OUTPUT_FILE = PROJECT_ROOT / "output" / "summary.json"

REQUIRED_COLUMNS = ["order_id", "order_date", "product", "quantity", "unit_price"]


def parse_row(row):
    """Validate one CSV row and convert its text values to proper types."""
    # A short row gives None for missing values, so fall back to "".
    values = {column: (row[column] or "").strip() for column in REQUIRED_COLUMNS}

    if not values["order_id"] or not values["product"]:
        raise ValueError("order_id and product must not be empty")

    quantity = int(values["quantity"])
    unit_price = float(values["unit_price"])
    if quantity <= 0:
        raise ValueError("quantity must be greater than 0")
    if not math.isfinite(unit_price) or unit_price < 0:
        raise ValueError("unit_price must be a number, 0 or higher")

    return {
        "order_id": values["order_id"],
        "order_date": datetime.strptime(values["order_date"], "%Y-%m-%d"),
        "product": values["product"],
        "quantity": quantity,
        "unit_price": unit_price,
    }


def load_orders(path):
    """Load all order rows from a CSV file."""
    orders = []
    # utf-8-sig also handles the hidden marker that Excel may add.
    with open(path, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        header = reader.fieldnames or []
        missing = [column for column in REQUIRED_COLUMNS if column not in header]
        if missing:
            raise ValueError(f"Missing column(s): {', '.join(missing)}")

        for row in reader:
            try:
                orders.append(parse_row(row))
            except ValueError as error:
                raise ValueError(f"Line {reader.line_num}: {error}") from error

    if not orders:
        raise ValueError("The file has no data rows")
    return orders


def row_revenue(order):
    """Revenue for one row."""
    return order["quantity"] * order["unit_price"]


def calculate_total_revenue(orders):
    """Sum of the revenue of every row."""
    return sum(row_revenue(order) for order in orders)


def calculate_average_order_value(orders):
    """Total revenue divided by the number of UNIQUE orders."""
    # A set keeps each order ID once, even if it has several rows.
    unique_order_ids = {order["order_id"] for order in orders}
    return calculate_total_revenue(orders) / len(unique_order_ids)


def calculate_top_products(orders, limit=5):
    """Return the products with the highest revenue, largest first."""
    revenue_by_product = defaultdict(float)  # missing keys start at 0.0
    units_by_product = Counter()             # missing keys start at 0

    for order in orders:
        revenue_by_product[order["product"]] += row_revenue(order)
        units_by_product[order["product"]] += order["quantity"]

    # Sort by revenue (descending), then by name if two revenues are equal.
    ranked = sorted(revenue_by_product.items(),
                    key=lambda item: (-item[1], item[0]))

    return [
        {
            "product": product,
            "revenue": round(revenue, 2),
            "units_sold": units_by_product[product],
        }
        for product, revenue in ranked[:limit]
    ]


def calculate_monthly_sales(orders):
    """Total revenue for each month, using YYYY-MM keys."""
    sales = defaultdict(float)
    for order in orders:
        month = order["order_date"].strftime("%Y-%m")
        sales[month] += row_revenue(order)

    # Sorting YYYY-MM text also puts the months in date order.
    return {month: round(sales[month], 2) for month in sorted(sales)}


def build_summary(orders):
    """Collect all metrics in one dictionary."""
    return {
        "total_revenue": round(calculate_total_revenue(orders), 2),
        "avg_order_value": round(calculate_average_order_value(orders), 2),
        "top_products": calculate_top_products(orders),
        "monthly_sales": calculate_monthly_sales(orders),
    }


def save_summary(summary, path):
    """Write the summary to a JSON file, creating the folder if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, mode="w", encoding="utf-8") as file:
        json.dump(summary, file, indent=2)


def print_summary(summary, orders):
    """Print the results in a readable form."""
    unique_orders = len({order["order_id"] for order in orders})

    print("REVENUE SUMMARY")
    print(f"Rows loaded:          {len(orders)}")
    print(f"Unique orders:        {unique_orders}")
    print(f"Total revenue:        Rs. {summary['total_revenue']:,.2f}")
    print(f"Average order value:  Rs. {summary['avg_order_value']:,.2f}")

    print("\nTop products by revenue:")
    for rank, item in enumerate(summary["top_products"], start=1):
        print(f"  {rank}. {item['product']}: Rs. {item['revenue']:,.2f} "
              f"({item['units_sold']} units)")

    print("\nMonthly sales:")
    for month, amount in summary["monthly_sales"].items():
        print(f"  {month}: Rs. {amount:,.2f}")


def main():
    """Read the command line, then load, calculate, save and print."""
    parser = argparse.ArgumentParser(description="Summarise order revenue.")
    parser.add_argument("input_file", nargs="?", type=Path, default=DEFAULT_INPUT,
                        help="CSV file to read (default: data/sample_orders.csv)")
    args = parser.parse_args()

    try:
        orders = load_orders(args.input_file)
        summary = build_summary(orders)
        save_summary(summary, OUTPUT_FILE)
    except FileNotFoundError:
        raise SystemExit(f"Error: file not found: {args.input_file}")
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"Error: {error}")

    print_summary(summary, orders)
    print(f"\nSaved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()