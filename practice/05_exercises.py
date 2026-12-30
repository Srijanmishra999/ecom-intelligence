
# Sample order data
ORDERS = [
    {"order_id": 101, "customer_id": "C001", "category": "Electronics", "amount": 2500, "status": "completed"},
    {"order_id": 102, "customer_id": "C002", "category": "Clothing", "amount": 1200, "status": "completed"},
    {"order_id": 103, "customer_id": "C001", "category": "Grocery", "amount": 800, "status": "completed"},
    {"order_id": 104, "customer_id": "C003", "category": "Electronics", "amount": 4000, "status": "cancelled"},
    {"order_id": 105, "customer_id": "C004", "category": "Clothing", "amount": 1500, "status": "completed"},
    {"order_id": 106, "customer_id": "C002", "category": "Electronics", "amount": 3000, "status": "completed"},
]

# Sample product data
PRODUCTS = [
    {"name": "USB Cable", "price": 199},
    {"name": "Mouse", "price": 799},
    {"name": "Backpack", "price": 1000},
    {"name": "Keyboard", "price": 1499},
    {"name": "Headphones", "price": 2999},
]


# Calculate average order value
def average_order_value(orders):
    """Return completed revenue divided by completed order count.
    Return 0 if there are no completed orders.
    """
    pass


# Filter products by price
def products_above_price(products, threshold):
    """Return names of products priced above the threshold."""
    pass


# Calculate sales totals by category
def sales_by_category(orders):
    """Return category-wise sales totals for completed orders."""
    pass


# Find unique customers
def unique_customers(orders):
    """Return customer IDs with at least one completed order."""
    pass


# Validation functions
def show(value):
    return sorted(value) if isinstance(value, set) else value


def check(label, actual, expected):
    if actual == expected:
        print(f"PASS: {label}")
    else:
        print(f"TODO: {label} (expected {show(expected)}, got {show(actual)})")


def run_checks():
    check("Average Order Value", average_order_value(ORDERS), 1800)
    check("AOV with no orders", average_order_value([]), 0)

    check(
        "Products above Rs. 1000",
        products_above_price(PRODUCTS, 1000),
        ["Keyboard", "Headphones"]
    )

    check(
        "Sales by category",
        sales_by_category(ORDERS),
        {"Electronics": 5500, "Clothing": 2700, "Grocery": 800}
    )

    check(
        "Unique customers",
        unique_customers(ORDERS),
        {"C001", "C002", "C004"}
    )


run_checks()
