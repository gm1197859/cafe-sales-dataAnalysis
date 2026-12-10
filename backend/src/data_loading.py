"""Safe, reproducible loading of the preserved raw cafe-sales CSV."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "cafe_sales.csv"

def load_raw_data(path: Path = RAW_PATH) -> pd.DataFrame:
    """Load source transactions as text so quality issues are retained for audit."""
    return pd.read_csv(path, dtype=str, keep_default_na=True)
