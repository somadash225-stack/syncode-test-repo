def calculate_discount(subtotal):
    if subtotal >= 1000:
        return 0.15
    elif subtotal >= 500:
        return 0.10
    return 0.0


def calculate_total(unit_price, quantity):
    if unit_price < 0:
        raise ValueError("Price cannot be negative")

    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    subtotal = unit_price * quantity
    discount = calculate_discount(subtotal)

    return round(subtotal * (1 - discount), 2)
