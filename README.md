# KAPDA. — 3D Clothes Store
Full-stack e-commerce clothes website by Abdulla Usama Sayyed (live version built as a 3D web app with drag-to-spin T-shirt, 6 colourways, cart, wishlist, COD checkout and orders).
This repo is the GitHub-ready runnable version: Python backend API + frontend, zero dependencies.
## Features
- 8-product catalogue, search and category filters, size selection
- Cart with free delivery over ₹999, cash-on-delivery checkout with validation
- JSON API: GET /api/products, POST / (checkout), unit-tested store logic
## Run
```bash
python3 app.py 8001   # open http://localhost:8001
python3 -m unittest discover -s tests -v
```
## Roadmap
Django/React production version, payments, admin panel, order database.
