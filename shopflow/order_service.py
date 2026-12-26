from shopflow.inventory import check_stock, reduce_stock
from shopflow.pricing import calculate_total
from shopflow.notifications import send_order_confirmation


def place_order(product_id, quantity, unit_price, customer_email):
    if quantity <= 0:
        raise ValueError("Quantity must be positive")

    if not check_stock(product_id, quantity):
        raise ValueError("Insufficient stock")

    total = calculate_total(unit_price, quantity)
    reduce_stock(product_id, quantity)

    send_order_confirmation(customer_email, product_id, quantity, total)

    return {
        "product_id": product_id,
        "quantity": quantity,
        "total": total,
        "status": "confirmed",
    }
