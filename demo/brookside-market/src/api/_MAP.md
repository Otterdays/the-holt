# src/api
**Purpose:** HTTP route handlers. One file per resource, and index.js mounts them all.
**Keywords:** routes, endpoints, REST, handlers, express, request, response, url, api

## Files
| File | What it does | Key symbols |
|---|---|---|
| `index.js` | Mounts every route file under /api and the Stripe webhook route. | `mountRoutes()` |
| `products.js` | Product catalogue endpoints: list and fetch one. | `listProducts()`, `getProduct()` |
| `cart.js` | Cart endpoints: add and remove items. | `addToCart()`, `removeFromCart()` |
| `orders.js` | Checkout endpoints: create an order and fetch it back. | `createOrder()`, `getOrder()` |
| `users.js` | Account endpoints: register and fetch the signed-in profile. | `registerUser()`, `getProfile()` |
| `auth.js` | Login and logout, session cookie handling. | `login()`, `logout()` |
| `webhooks.js` | Receives Stripe payment events and marks orders paid or failed. | `handleStripeWebhook()` |

## Connects to
- Uses: `../services/`, `../db/models/`, `../lib/validate.js`, `../lib/errors.js`
- Used by: `../server.js`
- Network: HTTP routes under /api (browser to server) and /webhooks (Stripe to server)
