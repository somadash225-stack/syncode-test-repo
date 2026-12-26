_inventory = {
    "laptop": 10,
    "mouse": 25,
    "keyboard": 15,
}


def check_stock(product_id, quantity):
    return _inventory.get(product_id, 0) >= quantity


def reduce_stock(product_id, quantity):
    if not check_stock(product_id, quantity):
        raise ValueError("Insufficient stock")

    _inventory[product_id] -= quantity


def get_stock(product_id):
    return _inventory.get(product_id, 0)
