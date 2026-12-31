"""Helper functions for loading order data."""

import csv


def load_orders(path):
    """Read a CSV file and return a list of dictionaries, one per order."""
    orders = []

    with open(path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["quantity"] = int(row["quantity"])
                row["unit_price"] = float(row["unit_price"])

            except (KeyError, TypeError, ValueError) as error:
                raise ValueError(
                    f"Invalid data on line {reader.line_num}: {error}"
                ) from error

            orders.append(row)

    return orders