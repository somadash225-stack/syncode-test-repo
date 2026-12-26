## Validation

- Unit price cannot be negative (raises `ValueError` with message "Price cannot be negative" if `unit_price < 0`).
- Quantity must be greater than zero (raises `ValueError` with message "Quantity must be positive" if `quantity <= 0`).