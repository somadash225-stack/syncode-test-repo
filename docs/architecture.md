# ShopFlow Architecture

## Overview

ShopFlow is a lightweight order-management system that handles product
inventory, pricing, order processing, and customer notifications.

## Modules

### Order Service
Coordinates the complete order workflow. It checks stock, calculates
the final price, updates inventory, and sends order confirmation.

### Inventory
Maintains available product quantities and prevents orders that exceed
available stock.

### Pricing
Calculates order subtotals and applies discounts based on purchase value.

### Notifications
Generates customer order-confirmation messages.

## Order Processing Flow

1. Customer submits an order.
2. Order service validates the requested quantity.
3. Inventory checks product availability.
4. Pricing calculates the discounted total.
5. Inventory is updated.
6. Notification service generates confirmation.

## Dependencies

- order_service depends on inventory.
- order_service depends on pricing.
- order_service depends on notifications.
