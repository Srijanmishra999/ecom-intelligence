
# Apply discount
def apply_discount(price, discount_percent):
    """Return the price after a percentage discount."""
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("Discount must be between 0 and 100")

    return price - (price * discount_percent / 100)


# Calculate tax
def add_tax(amount, tax_percent=18):
    """Return the amount including tax. 18 is only an example rate."""
    return amount + (amount * tax_percent / 100)


# Calculate complete order total
def order_total(price, quantity, discount_percent=0):
    """Apply discount first, then add tax."""
    subtotal = price * quantity
    discounted = apply_discount(subtotal, discount_percent)

    return round(add_tax(discounted), 2)


# Display calculation results
print(f"After discount: Rs. {apply_discount(1000, 15):.2f}")
print(f"With default tax: Rs. {add_tax(1000):.2f}")
print(f"With 5% tax: Rs. {add_tax(1000, tax_percent=5):.2f}")
print(f"Order total: Rs. {order_total(500, 2, discount_percent=10):.2f}")


# Handle invalid input
try:
    apply_discount(1000, 150)
except ValueError as error:
    print("Error:", error)


# Validation checks
assert apply_discount(1000, 15) == 850
assert add_tax(1000) == 1180
assert add_tax(1000, 5) == 1050
assert order_total(500, 2, 10) == 1062.0

print("All checks passed.")
