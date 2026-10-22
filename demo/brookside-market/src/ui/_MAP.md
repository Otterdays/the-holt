# src/ui
**Purpose:** React front end: app shell, global styles, and the pages and components folders.
**Keywords:** frontend, react, screens, pages, components, css, styling, router, browser

## Files
| File | What it does | Key symbols |
|---|---|---|
| `App.jsx` | React app shell: top-level router that maps URLs to pages. | `App` |
| `styles.css` | Global styles and colour variables. |  |

## Subfolders
- `pages/`: one file per screen (see `pages/_MAP.md`)
- `components/`: shared UI pieces (see `components/_MAP.md`)

## Connects to
- Uses: `pages/`, `components/`
- Used by: `../../public/index.html`
- Network: Calls the HTTP API under /api
