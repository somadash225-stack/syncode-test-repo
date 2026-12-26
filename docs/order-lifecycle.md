# Order Lifecycle

## Overview

The order lifecycle describes how ShopFlow processes a customer order
from submission to confirmation.

## Processing Steps

### 1. Order Submission
The customer provides a product ID, quantity, unit price, and email.

### 2. Quantity Validation
The order service checks that the requested quantity is positive.

### 3. Stock Verification
The inventory module checks whether sufficient stock is available.

### 4. Price Calculation
The pricing module calculates the subtotal and applicable discount.

### 5. Inventory Update
The inventory module reduces the available quantity after validation.

### 6. Customer Notification
The notification module generates an order confirmation message.

### 7. Order Confirmation
The service returns the product ID, quantity, total amount, and
confirmed status.

## Error Handling

- Invalid quantities raise a ValueError.
- Insufficient stock raises a ValueError.
- Invalid customer email raises a ValueError.

## Related Modules

- shopflow/order_service.py
- shopflow/inventory.py
- shopflow/pricing.py
- shopflow/notifications.py
