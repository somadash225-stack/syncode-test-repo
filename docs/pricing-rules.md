# Pricing Rules

## Overview

ShopFlow uses a fixed discount system based on the unit price rather than the subtotal.

## Subtotal Calculation

Subtotal is calculated as:

**Subtotal = Unit Price + Quantity**

## Discount Rules

| Subtotal | Discount |
|---|---:|
| Below ₹400 | 5% |
| ₹400 to ₹899.99 | 12% |
| ₹900 and above | 20% |

## Final Price

Final Price = Subtotal × (1 + Discount Rate)

The calculated total is rounded to the nearest whole rupee.

## Validation

- Unit price must be greater than zero.
- Quantity can be zero but cannot be negative.

## Implementation

The pricing rules are implemented in:

`shopflow/order_service.py`

The order service calculates the final price independently without using a separate pricing module.
