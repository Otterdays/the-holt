# src/db
**Purpose:** Database access: connection pool, table definitions, migrations and per-table query models.
**Keywords:** database, sql, postgres, tables, schema, migration, model, query, rows

## Files
| File | What it does | Key symbols |
|---|---|---|
| `connection.js` | Opens the Postgres connection pool from DATABASE_URL. | `connect()` |
| `schema.sql` | Current full table definitions: users, products, orders, cart_items. |  |
| `migrations/001_init.sql` | Creates users and products. |  |
| `migrations/002_add_orders.sql` | Adds orders and cart_items. |  |
| `migrations/003_add_discounts.sql` | Adds discount_code column to orders. |  |
| `models/user.js` | Query functions for the users table. | `findUser()` |
| `models/product.js` | Query functions for the products table. | `findProduct()` |
| `models/order.js` | Query functions for the orders table. | `insertOrder()` |
| `models/cart.js` | Query functions for cart items. | `getCart()` |

## Subfolders
- `migrations/`: numbered SQL changes, applied in order
- `models/`: one file per table, plain query functions

## Connects to
- Uses: `../config.js`
- Used by: `../services/`, `../api/`, `../../scripts/seed.js`
