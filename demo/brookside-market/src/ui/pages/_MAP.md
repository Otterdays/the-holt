# src/ui/pages
**Purpose:** One React component per screen.
**Keywords:** screens, views, routes, home, cart page, checkout page, account page

## Files
| File | What it does | Key symbols |
|---|---|---|
| `Home.jsx` | Landing page with featured products. | `Home` |
| `ProductPage.jsx` | Single product view with add-to-cart button. | `ProductPage` |
| `CartPage.jsx` | Shows cart lines and the running total. | `CartPage` |
| `Checkout.jsx` | Address and card form, submits the order. | `Checkout` |
| `Account.jsx` | Profile and past orders. | `Account` |

## Connects to
- Uses: `../components/`
- Used by: `../App.jsx`
