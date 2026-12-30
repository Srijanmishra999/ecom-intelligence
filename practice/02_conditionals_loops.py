
# Stock alert
stock = 4

if stock == 0:
    stock_status = "Out of stock"
elif stock < 5:
    stock_status = "Low stock"
else:
    stock_status = "In stock"

print("Stock status:", stock_status)

# Free shipping eligibility
cart_value = 450
is_prime_member = False

# Shipping is free if either condition is true.
if cart_value >= 499 or is_prime_member:
    shipping_fee = 0
else:
    shipping_fee = 40

print("Shipping fee: Rs.", shipping_fee)

# Calculate cart total
cart_prices = [299, 149, 999]
cart_total = 0

for item_price in cart_prices:
    cart_total += item_price

print("Cart total: Rs.", cart_total)

# Sell units until stock runs out
units_left = 3

while units_left > 0:
    units_left -= 1
    print("Sold 1 unit, remaining:", units_left)

# Process order amounts
order_amounts = [500, -1, 1200, 0, 700]
valid_total = 0

for amount in order_amounts:
    if amount == 0:
        break

    if amount < 0:
        continue

    valid_total += amount

print("Valid total: Rs.", valid_total)

# Validation checks
assert stock_status == "Low stock"
assert shipping_fee == 40
assert cart_total == 1447
assert units_left == 0
assert valid_total == 1700

print("All checks passed.")
