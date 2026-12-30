
# Shopping cart using a list
cart = ["Mouse", "Keyboard"]
cart.append("USB Cable")
cart.remove("Mouse")

print("Cart:", cart)
print("First item:", cart[0])


# Fixed product details using a tuple
product = ("SKU-101", "Keyboard", 1499)
sku, name, price = product

print(f"{sku}: {name} costs Rs. {price}")


# Order information using a dictionary
order = {"order_id": 101, "customer_id": "C001", "amount": 2500}
order["status"] = "completed"

print("Order amount: Rs.", order["amount"])
print("Coupon:", order.get("coupon", "none"))

for key, value in order.items():
    print(f"  {key} = {value}")


# Unique product categories using a set
sold = ["Electronics", "Clothing", "Electronics", "Grocery", "Clothing"]
categories = set(sold)

# Sort the set before printing because sets have no fixed order.
print("Categories:", sorted(categories))
print("Has Grocery:", "Grocery" in categories)


# Validation checks
assert cart == ["Keyboard", "USB Cable"]
assert price == 1499
assert order["status"] == "completed"
assert len(categories) == 3

print("All checks passed.")
