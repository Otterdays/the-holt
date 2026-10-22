# Project Map: Brookside Market
Last mapped: 2026-10-21 · commit no git · by Claude Sonnet 5.5

## What this is
Brookside Market is a small online shop. Customers browse products, fill a cart and check out with Stripe. The server is Node.js with Express and Postgres, and the front end is React.

## How to run
- `npm install`
- `npm run seed`
- `npm start`
- `npm test`

## Layout
| Folder | What lives there | Map |
|---|---|---|
| `src/` | All application code. |  |
| `src/api/` | HTTP route handlers, one file per resource. | `src/api/_MAP.md` |
| `src/services/` | Business rules: pricing, stock, payments, shipping, tax, email. | `src/services/_MAP.md` |
| `src/db/` | Connection, schema, migrations and per-table models. | `src/db/_MAP.md` |
| `src/lib/` | Small shared helpers: logging, money, validation, errors. | `src/lib/_MAP.md` |
| `src/ui/` | React front end: shell, pages, components. | `src/ui/_MAP.md` |
| `tests/` | Jest tests for pricing, orders, auth and inventory. | this file |
| `scripts/` | One-off operations: seed data and database backup. | this file |
| `docs/` | API reference and deployment notes. | this file |
| `public/` | Static files served as-is: HTML shell and product photos. | this file |

## Quick lookup
| Looking for… | Go to |
|---|---|
| where the order total is calculated | `src/services/pricing.js` → `calculateTotal()` |
| where discount codes are applied | `src/services/pricing.js` → `applyDiscount()` |
| login, logout, sessions, auth | `src/api/auth.js` → `login()` |
| charging a card, Stripe, refunds | `src/services/payments.js` → `chargeCard()` |
| Stripe webhook, payment confirmed | `src/api/webhooks.js` → `handleStripeWebhook()` |
| stock, inventory, reserving items | `src/services/inventory.js` → `reserveStock()` |
| receipt email, sending mail | `src/services/email.js` → `sendReceipt()` |
| shipping cost, delivery price | `src/services/shipping.js` → `quoteShipping()` |
| sales tax, VAT | `src/services/tax.js` → `taxFor()` |
| database connection, pool | `src/db/connection.js` → `connect()` |
| table definitions, columns | `src/db/schema.sql` |
| money formatting, cents, currency | `src/lib/money.js` → `toCents()`, `fromCents()` |
| request validation, bad input | `src/lib/validate.js` → `validate()` |
| errors and status codes | `src/lib/errors.js` → `AppError` |
| logging | `src/lib/logger.js` → `log()` |
| checkout screen, card form | `src/ui/pages/Checkout.jsx` |
| cart screen | `src/ui/pages/CartPage.jsx` |
| seed demo data | `scripts/seed.js` → `seed()` |
| deploy, Docker, hosting | `docs/DEPLOY.md`, `Dockerfile` |
| environment variables | `.env.example`, read in `src/config.js` |
| **how to add a new API endpoint** | create a route file in `src/api/`, then register it in `src/api/index.js` → `mountRoutes()` |
| **how to add a new database table** | new numbered file in `src/db/migrations/`, update `src/db/schema.sql`, add a model in `src/db/models/` |
| **how to add a new page** | component in `src/ui/pages/`, then add its route in `src/ui/App.jsx` |
| **how to add a new UI component** | file in `src/ui/components/`, reuse `src/ui/components/Button.jsx` for styling |
| **how to add a new environment variable** | list the name in `.env.example`, read it in `src/config.js` |
| **how to add a new business rule** | write it in `src/services/`, call it from the route in `src/api/`, test in `tests/` |

## Files (root and folders without their own map)
| File | What it does | Key symbols |
|---|---|---|
| `package.json` | npm scripts (start, seed, test) and dependency list. |  |
| `README.md` | Setup and run instructions. |  |
| `.env.example` | Names of the environment variables the app reads. No values. |  |
| `Dockerfile` | Container build used for deployment. |  |
| `src/server.js` | Entry point. Boots the HTTP server, mounts the API routes and connects the database. | `start()` |
| `src/config.js` | Reads environment variables once and exports them as a single config object. | `config` |
| `tests/pricing.test.js` | Unit tests for totals, discounts and rounding. |  |
| `tests/orders.test.js` | Integration tests for the checkout endpoints. |  |
| `tests/auth.test.js` | Login and logout tests. |  |
| `tests/inventory.test.js` | Stock reservation tests. |  |
| `scripts/seed.js` | Fills the database with demo products and a test user. | `seed()` |
| `scripts/backup.sh` | Dumps the database to a dated file. |  |
| `docs/API.md` | Endpoint reference with example requests. |  |
| `docs/DEPLOY.md` | How the app is built and deployed with Docker. |  |
| `public/index.html` | HTML shell that loads the React bundle. |  |

## Not mapped
- `node_modules/`: installed dependencies, skipped.
- `public/img/`: about 12 product photos, not listed one by one.
- `.env`: exists, not opened.

## Known oddities
- `src/lib/cache.js` is not imported anywhere, so it looks like dead code.
- `src/ui/components/PriceTag.jsx` defines its own `formatPrice()` instead of using `src/lib/money.js`.
- `src/services/tax.js` and `src/services/shipping.js` each hard-code their own country rate table.
