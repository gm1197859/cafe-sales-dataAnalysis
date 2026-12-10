"""Dataset profiling utilities used before any transformation."""
import pandas as pd

def inspect_data(df: pd.DataFrame) -> dict:
    """Return dimensions, types, nulls, duplicates and sentinel-value counts."""
    sentinel = df.astype(str).apply(lambda col: col.str.strip().str.upper().isin(["ERROR", "UNKNOWN", "MISSING"])).sum()
    return {
        "rows": int(len(df)), "columns": int(len(df.columns)),
        "column_names": list(df.columns), "data_types": {k: str(v) for k, v in df.dtypes.items()},
        "missing_values": {k: int(v) for k, v in df.isna().sum().items()},
        "duplicate_rows": int(df.duplicated().sum()),
        "sentinel_values": {k: int(v) for k, v in sentinel.items()},
        "variable_types": {
            "quantitative": ["Quantity", "Price Per Unit", "Total Spent"],
            "qualitative": ["Transaction ID", "Item", "Payment Method", "Location", "Transaction Date"],
            "discrete": ["Quantity"], "continuous": ["Price Per Unit", "Total Spent"],
            "nominal": ["Item", "Payment Method", "Location"], "ordinal": []
        }
    }
