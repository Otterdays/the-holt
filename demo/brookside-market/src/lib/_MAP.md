# src/lib
**Purpose:** Small shared helpers with no business logic.
**Keywords:** utils, helpers, logging, money, cents, currency, validation, errors, cache

## Files
| File | What it does | Key symbols |
|---|---|---|
| `logger.js` | Tiny structured logger used everywhere instead of console.log. | `log()` |
| `money.js` | Converts between dollars and integer cents. All prices are stored as cents. | `toCents()`, `fromCents()` |
| `validate.js` | Checks request bodies against simple schemas and throws AppError on mismatch. | `validate()` |
| `errors.js` | Shared error class carrying an HTTP status code. | `AppError` |
| `cache.js` | In-memory cache with expiry. | `getCached()` |

## Connects to
- Uses: nothing outside this folder
- Used by: `../api/`, `../services/`
