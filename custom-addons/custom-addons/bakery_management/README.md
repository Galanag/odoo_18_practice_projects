# Bakery Management Module

## Objective
This Odoo module manages bakery products and customer orders. It demonstrates the use of Odoo ORM methods and API decorators in a real-world scenario.

## Features Implemented
- **Two main models**: `bakery.product` and `bakery.order` (with `bakery.order.line` as a helper for order lines).
- **API Decorators**:
  - `@api.depends`: For computed fields `availability`, `double_price` (product), `total_amount` (order), `subtotal` (order line).
  - `@api.onchange`: Dynamic update of `customer_code` and warning on short customer name; sets `unit_price` when product is selected in order line.
  - `@api.constrains`: Validates positive price/stock on product, non-empty customer name on order, positive quantity on order lines.
  - `@api.model`: Used in `create_sample_order` to create records via code.
- **ORM Methods Demonstrated**:
  - `create`, `write`, `unlink`: Overridden in both models to add business logic (e.g., prevent deletion of products used in orders, restrict order deletion based on status).
  - `search`, `filtered`, `mapped`: Used in `action_show_expensive_products` to find products with price > 10 and display their names.
  - `read_group`: Used in `action_order_statistics` to group orders by status and sum total amounts.
- **Dynamic Form Updates**:
  - Changing product price automatically updates `double_price` and `availability`.
  - Changing customer name updates `customer_code` and shows a warning if name is too short.
  - Selecting a product in an order line auto-fills the unit price.
- **Validations**:
  - Product price and stock cannot be negative.
  - Customer name cannot be empty.
  - Order line quantity must be positive.
  - Cannot confirm an order with zero total amount.
- **Additional Features**:
  - Order status workflow: Draft → Confirmed → Done / Cancelled.
  - Archive/unarchive orders.
  - Demo data loaded automatically (products and orders).
  - One-click "Create Sample Order" button (uses `@api.model`).
  - "Order Statistics" button showing aggregated data using `read_group`.
  - "Show Expensive Products" button demonstrating `filtered` and `mapped`.

## How to Test the Module
1. Install the module.
2. Go to **Bakery > Products**:
   - Create/edit products. Change price or stock and see computed fields update automatically.
   - Click "Show Expensive Products" to see a notification with products priced above 10.
   - Try to delete a product that is used in an order (will be prevented).
3. Go to **Bakery > Orders**:
   - Create a new order. Enter a customer name – `customer_code` is generated automatically.
   - Add order lines. Select a product – unit price is auto-filled.
   - Change quantities – subtotal and total amount update automatically.
   - Try to confirm an order with zero total (will be prevented).
   - Use the status buttons (Confirm, Done, Cancel, Set to Draft).
   - Click "Order Statistics" to see a grouped summary.
   - Click "Create Sample Order" – a new draft order is created using `@api.model`.
   - Archive/unarchive orders using the button.
4. Check the server logs (if any custom logging added) to see ORM method overrides in action.

## ORM Methods & Decorators Summary
| Decorator/Method | Location | Purpose |
|----------------|----------|---------|
| `@api.depends` | Product: availability, double_price; Order: total_amount; OrderLine: subtotal | Auto-recompute fields when dependencies change |
| `@api.onchange` | Order: customer_name; OrderLine: product_id | Dynamic form updates (customer code, unit price) |
| `@api.constrains` | Product: price, stock; Order: customer_name; OrderLine: quantity | Validate data before saving |
| `@api.model` | Order.create_sample_order | Create records programmatically |
| Override `create` | Product, Order, OrderLine | Custom logic on record creation |
| Override `write` | Product, Order | Extra validation/actions on update |
| Override `unlink` | Product, Order | Prevent deletion based on conditions |
| `search`, `filtered`, `mapped` | Product.action_show_expensive_products | ORM query and data transformation |
| `read_group` | Order.action_order_statistics | Aggregation of records by group |

## Example Records (Demo Data)
The module includes demo data:
- **Products**: Croissant (2.50€), Baguette (1.80€), Chocolate Cake (15.00€)
- **Orders**:
  - Alice Johnson (confirmed) with 4 croissants and 2 baguettes.
  - Bob Smith (draft) with 1 chocolate cake.

These can be used immediately to test all features.

## Notes
- The module follows Odoo coding standards and is installable on Odoo 16/17.
- No external dependencies; only requires `base` module.
- All features are accessible via the standard Odoo interface.