# Project Architecture

`raw CSV → Pandas inspection/cleaning/transformation → processed CSV + JSON + PNG charts → Flask API → HTML/CSS/JS dashboard`

- `backend/src`: modular, reusable processing and API modules.
- `backend/data/raw`: immutable copied source.
- `backend/data/processed`: generated cleaned dataset and dashboard JSON.
- `frontend`: responsive Chart.js dashboard.
- `reports`: generated visuals and evidence-based findings.
