
# Basic product data
product_name = "Wireless Mouse"
price = 799.0
quantity_in_stock = 25
is_available = True
discount_code = None

print("Product:", product_name)
print("Price: Rs.", price)
print("Stock:", quantity_in_stock)
print("Available:", is_available)
print("Discount code:", discount_code)

# Checking data types
print(type(product_name).__name__, type(price).__name__,
      type(quantity_in_stock).__name__, type(is_available).__name__)

# Type conversion
# Data from CSV files or web forms usually arrives as text.
# Convert it to a number before doing calculations.
price_text = "1499.50"
quantity_text = "3"
line_total = float(price_text) * int(quantity_text)
print(f"Line total: Rs. {line_total:.2f}")

# Calculations
discount_percent = 10
discounted_price = price - (price * discount_percent / 100)
stock_value = price * quantity_in_stock

print(f"Discounted price: Rs. {discounted_price:.2f}")
print(f"Stock value: Rs. {stock_value:.2f}")

# Validation checks
assert line_total == 4498.5
assert round(discounted_price, 2) == 719.10
assert stock_value == 19975.0

print("All checks passed.")
