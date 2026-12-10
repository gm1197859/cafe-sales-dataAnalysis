# Data Connectivity

Run `python src/main.py` from `backend` to generate `frontend/assets/dashboard_data.json`. The static dashboard reads that file for initial results. Run `python src/app.py` from `backend`, then open `http://127.0.0.1:5000/` for interactive filtering.

`GET /api/dashboard` accepts optional `start`, `end`, `product`, `payment_method`, and `location` query parameters. It returns KPI, series, and filter JSON calculated from `cafe_sales_cleaned.csv`.
