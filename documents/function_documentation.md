# Function Documentation

| Function | Purpose | Input → Output | Libraries |
|---|---|---|---|
| `load_raw_data` | Loads raw values without premature typing | CSV path → DataFrame | Pandas |
| `inspect_data` | Profiles schema and quality | DataFrame → dictionary | Pandas |
| `clean_data` | Standardizes, validates, and audits records | raw DataFrame → clean DataFrame, audit | Pandas, NumPy |
| `transform_data` | Adds calendar and revenue fields | clean DataFrame → analysis DataFrame | Pandas |
| `analyze` | Calculates KPIs and grouped measures | DataFrame → JSON-safe dictionary | Pandas |
| `save_charts` | Exports EDA graphics | analysis dictionary → PNG files | Matplotlib, Seaborn |

The cleaning rule removes duplicate full rows and records missing a required field, non-positive quantity, or negative price. Missing categoricals become `Unspecified`; source-reported totals are retained for validation, while calculated revenue is used in KPIs.
