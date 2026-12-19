# ==============================================================================
# Practical Dictionary Use: Nested Inventory & Billing Manager
# Topic: Working with Nested Dictionaries (Dict inside a Dict)
# ==============================================================================
# Real-world structured data (like JSON APIs, databases, and e-commerce catalogs)
# is heavily represented as nested dictionaries.

# Outer dictionary maps a unique product SKU (code) -> inner product details dict
inventory = {
    "P101": {"name": "Mechanical Keyboard", "category": "Electronics", "price": 4500, "stock": 8},
    "P102": {"name": "Wireless Mouse", "category": "Electronics", "price": 1800, "stock": 3},
    "P103": {"name": "Python Handbook", "category": "Books", "price": 950, "stock": 15},
    "P104": {"name": "USB-C Hub", "category": "Accessories", "price": 2200, "stock": 2},
    "P105": {"name": "Desk Lamp", "category": "Accessories", "price": 1600, "stock": 6},
}


def display_inventory(store):
    """Print the entire store inventory in a clean table format."""
    print(f"{'SKU':<6} {'Product':<22} {'Category':<13} {'Price':>8} {'Stock':>6}")
    print("-" * 60)
    for sku, details in store.items():
        print(
            f"{sku:<6} {details['name']:<22} {details['category']:<13} "
            f"{details['price']:>8} {details['stock']:>6}"
        )


def find_low_stock(store, threshold=5):
    """Return a dict of products whose stock is below the given threshold."""
    # Dictionary comprehension filtering over nested values
    return {
        sku: info["name"]
        for sku, info in store.items()
        if info["stock"] < threshold
    }


def restock_item(store, sku, quantity):
    """Increase stock for an existing SKU if found."""
    if sku not in store:
        print(f"[Error] SKU '{sku}' not found in inventory.")
        return
    store[sku]["stock"] += quantity
    print(f"[Restocked] {store[sku]['name']} (+{quantity}) -> New stock: {store[sku]['stock']}")


def checkout_cart(store, cart):
    """
    Process a customer's shopping cart (dict of {sku: quantity}).
    Validates availability, deducts stock, applies a 10% discount over 5000,
    and prints an itemized receipt.
    """
    subtotal = 0
    print("\n=== Checkout Receipt ===")

    for sku, qty in cart.items():
        # Guard against invalid SKUs or insufficient stock
        if sku not in store:
            print(f"  [Skipped] Unknown product code: {sku}")
            continue

        product = store[sku]
        if qty > product["stock"]:
            print(
                f"  [Skipped] {product['name']}: requested {qty}, "
                f"only {product['stock']} left."
            )
            continue

        # Deduct purchased quantity and compute line total
        product["stock"] -= qty
        line_total = product["price"] * qty
        subtotal += line_total
        print(f"  {product['name']:<22} x{qty:<3} = Rs. {line_total}")

    # Apply a 10% bulk discount if subtotal reaches Rs. 5000
    discount = subtotal * 0.10 if subtotal >= 5000 else 0
    grand_total = subtotal - discount

    print("-" * 40)
    print(f"  Subtotal : Rs. {subtotal:.2f}")
    print(f"  Discount : Rs. {discount:.2f}")
    print(f"  Total    : Rs. {grand_total:.2f}")


def inventory_value_by_category(store):
    """Calculate total stock value (price * stock) grouped by product category."""
    category_totals = {}
    for info in store.values():
        category = info["category"]
        item_value = info["price"] * info["stock"]
        category_totals[category] = category_totals.get(category, 0) + item_value
    return category_totals


if __name__ == "__main__":
    print("=== Initial Inventory ===")
    display_inventory(inventory)

    # 1. Check which items need restocking
    print("\nLow-stock alerts (< 5 units):", find_low_stock(inventory, threshold=5))

    # 2. Restock USB-C Hub before customers buy it
    restock_item(inventory, "P104", 5)

    # 3. Simulate a customer checkout using a cart dictionary {sku: quantity}
    customer_cart = {
        "P101": 1,  # Mechanical Keyboard
        "P103": 2,  # Python Handbook
        "P104": 2,  # USB-C Hub
        "P999": 1,  # Invalid SKU to demonstrate safe handling
    }
    checkout_cart(inventory, customer_cart)

    # 4. Summarize remaining inventory value per category
    print("\n=== Remaining Inventory Value by Category ===")
    for cat, total_val in inventory_value_by_category(inventory).items():
        print(f"  {cat:<15}: Rs. {total_val}")
