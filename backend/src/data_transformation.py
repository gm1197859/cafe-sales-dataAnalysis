"""Feature engineering for calendar and transaction analysis."""
import pandas as pd

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Add calendar fields and a stable transaction-level revenue field."""
    out = df.copy()
    out["year"] = out.transaction_date.dt.year
    out["month"] = out.transaction_date.dt.to_period("M").astype(str)
    out["day"] = out.transaction_date.dt.day
    out["weekday"] = out.transaction_date.dt.day_name()
    out["revenue"] = out["calculated_revenue"]
    return out
