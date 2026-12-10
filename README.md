# Cafe Sales Analytics

An end-to-end, auditable cafe sales project with a Pandas pipeline, generated EDA, Flask API, and responsive dashboard.

## Run

```powershell
cd backend
python -m pip install -r requirements.txt
python src/main.py
python src/app.py
```

Visit `http://127.0.0.1:5000/`. The first command preserves `data/raw/cafe_sales.csv`; `main.py` outputs cleaned data, JSON, visuals, and actual findings. See `business/`, `documents/`, and `reports/` for requirements, architecture, data flow, and reporting.
