def send_order_confirmation(email, product_id, quantity, total):
    if not email or "@" not in email:
        raise ValueError("Invalid customer email")

    message = (
        f"Order confirmed for {quantity} units of {product_id}. "
        f"Total amount: ₹{total}"
    )

    print(f"Sending confirmation to {email}: {message}")

    return {
        "email": email,
        "message": message,
        "sent": True,
    }
