"""Auditable business-rule cleaning for cafe sales transactions."""
import numpy as np
import pandas as pd

SENTINELS = {"ERROR", "UNKNOWN", "MISSING", "", "NAN", "NONE"}

def clean_data(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean values, retain valid sales, and record each decision in an audit log."""
    df = raw.copy()
    df.columns = (df.columns.str.strip().str.lower().str.replace(r"[^a-z0-9]+", "_", regex=True).str.strip("_"))
    before = len(df)
    df = df.drop_duplicates().copy()
    duplicates_removed = before - len(df)
    for col in df.columns:
        if df[col].dtype == object:
            df[col] = df[col].astype(str).str.strip()
            df[col] = df[col].mask(df[col].str.upper().isin(SENTINELS))
    for col in ["quantity", "price_per_unit", "total_spent"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df["transaction_date"] = pd.to_datetime(df["transaction_date"], format="%d-%m-%Y", errors="coerce")
    # Revenue is recomputed where quantity and unit price are valid; reported total is only a validation field.
    df["calculated_revenue"] = df["quantity"] * df["price_per_unit"]
    df["total_mismatch"] = df["total_spent"].notna() & ~np.isclose(df["total_spent"], df["calculated_revenue"], equal_nan=False)
    required = ["transaction_id", "item", "quantity", "price_per_unit", "transaction_date"]
    valid = df[required].notna().all(axis=1) & (df["quantity"] > 0) & (df["price_per_unit"] >= 0)
    invalid_removed = int((~valid).sum())
    cleaned = df.loc[valid].copy()
    cleaned["payment_method"] = cleaned["payment_method"].fillna("Unspecified").str.title()
    cleaned["location"] = cleaned["location"].fillna("Unspecified").str.title()
    cleaned["item"] = cleaned["item"].str.title()
    audit = {"raw_rows": before, "duplicate_rows_removed": duplicates_removed,
             "invalid_rows_removed": invalid_removed, "valid_rows": int(len(cleaned)),
             "total_spent_mismatches": int(cleaned["total_mismatch"].sum()),
             "revenue_rule": "quantity × price_per_unit is the authoritative revenue field"}
    return cleaned, audit
