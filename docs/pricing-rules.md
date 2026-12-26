# Pricing Rules

## Overview

ShopFlow uses a subtotal-based discount system to calculate the
final amount payable by a customer.

## Subtotal Calculation

Subtotal is calculated as:

Unit Price × Quantity

## Discount Rules

| Subtotal | Discount |
|---|---|
| Below ₹500 | 0% |
| ₹500 to ₹999.99 | 10% |
| ₹1000 and above | 15% |

## Final Price

Final Price = Subtotal × (1 - Discount Rate)

The calculated total is rounded to two decimal places.

## Validation

- Unit price cannot be negative.
- Quantity must be greater than zero.

## Implementation

The pricing rules are implemented in:

`shopflow/pricing.py`

The order service uses the pricing module to calculate the final
amount before updating inventory.
