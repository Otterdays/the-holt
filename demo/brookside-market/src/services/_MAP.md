# src/services
**Purpose:** Business rules: pricing, stock, payments, shipping, tax and email. No HTTP code lives here.
**Keywords:** business logic, price, cost, total, discount, coupon, stock, payment, stripe, charge, refund, shipping, tax, email, receipt

## Files
| File | What it does | Key symbols |
|---|---|---|
| `pricing.js` | Works out what a cart costs: line totals, discounts, tax and shipping added together. | `calculateTotal()`, `applyDiscount()` |
| `inventory.js` | Holds stock for a cart and releases it again if checkout is abandoned. | `reserveStock()`, `releaseStock()` |
| `payments.js` | Talks to Stripe: charge a card and refund an order. | `chargeCard()`, `refund()` |
| `email.js` | Sends transactional email, currently only the order receipt. | `sendReceipt()` |
| `shipping.js` | Shipping price quotes by destination country and weight. | `quoteShipping()` |
| `tax.js` | Sales tax by country. | `taxFor()` |

## Connects to
- Uses: `../db/models/`, `../lib/money.js`, `../config.js`
- Used by: `../api/`
- Network: Stripe API (payments), SMTP server (email)
